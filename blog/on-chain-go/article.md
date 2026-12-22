# What If We Built a 100% On-Chain Go Game on Ethereum? (P. 1)

Originally published on [CoinsBench](https://coinsbench.com/what-if-we-built-a-100-on-chain-go-game-on-ethereum-p-1-3aeb21ecc3dd).

I want to build a Go game whose state and rules live entirely in a smart contract on Ethereum. Every move, capture, and final score should be checked by the contract itself.

The idea comes from a frustration with how often blockchain applications move their actual computation elsewhere. Ethereum IS a world computer. Is it really so hard just to build the systems on-chain? I wanted to find out.

Go looks inviting at first. However, the scale of computation makes it a great example of a complex system with variable gas consumption. So what exactly are the rules of Go that we’ll need to implement on-chain?

## The rules to understand

Board and turns. Go is played on the intersections of a grid. The standard board is 19 × 19. Black and White alternate turns, with Black moving first. A player can place a stone on an empty point or pass.

Groups and liberties. Stones of the same color connected horizontally or vertically form a group. Diagonal contact does not count. A liberty is an empty point horizontally or vertically adjacent to a stone in the group. Each point counts once, even if it touches several stones in the group.

Captures and suicide. When a move removes an opposing group’s last liberty, its stones are removed from the board. In my version, the moving player’s resulting group must have at least one liberty after any captures. Otherwise, the move is suicide and is rejected.

Ko. A move cannot restore the board position that existed immediately before the opponent’s last action. This prevents immediate capture and recapture from cycling between two positions. Some rulesets impose stricter repetition rules, but I will use this rule because it is the one I am used to.

Passing and scoring. Two consecutive passes end play. Area scoring counts a player’s stones and controlled empty points. My on-chain version counts only stones, which changes the game’s objective.

## Board and turns

The contract needs to track whose turn it is and reject placements on occupied points. To evaluate a placement, it also needs to identify the point’s neighbors. That was the first challenge I tackled.

My first idea was a hardcoded table listing every point’s neighbors. I expected embedding the table in contract code instead of keeping it in persistent storage to save gas.

But the table would still need a lookup mechanism, and I could not declare it as the immutable array I initially imagined: Solidity supports immutable value types, but not arrays.

Eventually, I realized that arithmetic offered a simpler approach. Number the points from 0 to 360, row by row. For an index i, its row is i / 19 using integer division, and its column is i % 19. A point has up to four neighbors, depending on whether it is in the interior, on an edge, or at a corner.

```solidity
// Solidity Code
uint16 constant SIZE = 19;
uint16 constant POINTS = SIZE * SIZE;
function neighbors(uint16 index)
 internal pure
 returns (uint16[4] memory n, uint8 count)
{
 require(index < POINTS, "Outside board");
 uint16 row = index / SIZE;
 uint16 col = index % SIZE;
if (col > 0) n[count++] = index - 1;
 if (col + 1 < SIZE) n[count++] = index + 1;
 if (row > 0) n[count++] = index - SIZE;
 if (row + 1 < SIZE) n[count++] = index + SIZE;
}
```

The column checks prevent the last point in one row from becoming a neighbor of the first point in the next. The row checks handle the top and bottom. The initial check rejects an index outside the board entirely.

An interior point has 4 neighbors, an edge point 3, and a corner 2. Blue circles mark neighboring points.

This method requires no storage reads for neighbor discovery. I would still benchmark it against a concrete alternative before claiming a gas saving. For now, its appeal is that it is small, easy to check, and independent of a generated table.

## Groups and liberties

The board needs to answer two different questions: what color occupies this point, and which group does its stone belong to?

A group also needs a way to enumerate its stones. When it is captured, the contract must clear every member from the board. A cached liberty count alone cannot tell it which points to remove.

The starting model I am considering keeps a color at each board point, a mapping from occupied points to group IDs, and a member list for each group. Group ID zero can be reserved for empty points.

```solidity
// Solidity Code
enum Color { Empty, Black, White }
struct Group {
 Color color;
 uint16[] stones;
 uint256 libertiesLow;
 uint256 libertiesHigh;
}
Color[361] board;
mapping(uint16 => uint16) groupOf;
mapping(uint16 => Group) groups;
```

The two liberty fields describe one candidate representation: a bitmap. Each board point gets one bit. A set bit means that point is a liberty of the group.

This would let the contract remove a played point from a liberty set and combine two sets with bitwise operations. It also makes the essential distinction visible: liberties are a set of board points, not a sum of local empty neighbors.

Suppose two black groups each have six liberties. They share two of those points. Together they have ten distinct liberties, not twelve. If Black joins them by playing on one shared point, that point stops being a liberty. Any newly adjacent empty points must then be added.

Groups A and B share C3 and C4 as liberties. After C3 connects them, C4 counts once and C2 becomes a liberty. Blue circles on the right mark all 10 liberties; green marks the new stone.

A bitmap is a proposal to test, not a settled optimization. It adds stored data that must remain consistent with the board. An alternative is to discover a group’s stones and liberties by traversal when needed, reducing persistent bookkeeping at the cost of repeated reads.

Even with bitmaps, merging groups has a separate cost. With the direct groupOf mapping above, stones from the absorbed group need their group IDs updated. One candidate is to absorb the smaller member list into the larger one. The one thing to know here is that this merging is not constant-cost.

## Captures and suicide

Consider Black playing at C3 in the position below. The black stones at B3 and B4 form group A. Those at D3 and D4 form group B. White’s stone at C4 has one remaining liberty, C3, because its other neighbors are black.

Playing C3 connects groups A and B and captures White at C4. The cleared point becomes a liberty of the merged group and of the separate black stone at C5.

This one move joins A and B and captures White’s stone. The processing order matters.

First, check the basic conditions: the game is active, it is Black’s turn, C3 is inside the board, and the point is empty.

Next, inspect the neighboring points and collect distinct friendly and enemy group IDs. Distinct matters here. If the new stone touches two stones from the same enemy group, playing C3 removes one liberty from that group, not two.

Then evaluate the captures. White’s group loses C3, its last liberty, so C4 becomes empty. That newly empty point becomes a liberty of the black groups beside it, including the separate black stone at C5.

The friendly groups join through the new stone. Their combined liberty set excludes C3 and includes the newly emptied C4, as well as C2 below the new stone. Shared liberties count once. In this example, the resulting group has ten liberties.

Now check the resulting friendly group for suicide. Looking only for an empty neighbor of the new stone would be insufficient: a stone can connect to a friendly group whose liberties are elsewhere. Captures must be reflected in this check too.

Finally, check repetition. Capturing an enemy does not automatically make a move legal; an immediate recapture can still violate ko. Once every check passes, the contract commits the new state, resets the pass counter, and switches turns.

## Gas Efficiency of the move

It is also useful to validate a proposed move before submitting it. The contract can revert a transaction if any rule is violated. This rolls back state changes, but the gas already consumed still has to be paid for.

Before asking the player to sign a transaction, the client can simulate the move with eth_call, setting the from field to the player’s address. The node executes the call without creating a blockchain transaction. This lets the interface warn the player if the move would be rejected.

The simulation uses a snapshot of the chain’s state. That state may change before the transaction is included, so the contract must run all checks again during execution. This improves the user experience while leaving the contract fully responsible for enforcing the rules.

## Ko

Simple ko prevents a move from restoring the board position that existed immediately before the opponent’s last action. Imagine a position P becoming Q when Black captures one stone. White cannot immediately recapture and return to P.

The hash comparison therefore needs P. Saving only Q after Black’s move would compare White’s candidate against the wrong position.

One way to express the required update is this schematic helper:

```solidity
// Solidity Code
bytes32 public previousPositionHash;
function checkKoAndAdvance(
 bytes32 beforeHash,
 bytes32 afterHash
) internal {
 require(afterHash != previousPositionHash, "Ko");
 previousPositionHash = beforeHash;
}
```

Here, beforeHash represents the board before the current move, and afterHash represents the candidate board after placement and captures. Both must be computed from the contract’s board data using the same encoding. They are not hashes a player is allowed to supply as proof. At game creation, the stored hash should be initialized to the starting board’s hash.

Passes need corresponding handling: a pass does not change the board, but it advances which prior position matters. For this simple-ko design, it should update previousPositionHash to the current board hash without applying the placement comparison.

This handles immediate repetition only. Positional superko prohibits restoring any earlier board coloring, which requires a way to check a longer history. Tromp-Taylor, for example, uses positional superko.

Keeping one historical hash is compact. Computing a hash from the entire board still requires reading and encoding that board. I need to measure that cost rather than describe the whole mechanism as cheap because its stored history fits in one slot.

## Passing and scoring

For the prototype, two consecutive passes end play. A successful stone placement resets the pass counter. Once the game has ended, further moves and passes must be rejected.

The difficult part is deciding what position gets scored and what scoring means. Different rulesets handle territory, dead stones, and disputes differently. Ending play and scoring need to be designed together.

My initial scoring shortcut was to count the black and white stones still on the board. That is useful while testing placement and capture mechanics, but it changes the objective of the game. Players are rewarded for filling empty space they already control, as long as their groups retain liberties.

It should be labeled provisional stone-count scoring. It is not Tromp-Taylor scoring: those rules count occupied points plus empty points that reach only one color.

Area scoring looks like a reasonable next candidate to investigate. The contract could traverse each connected empty region and inspect the colors along its boundary. A region touching only Black contributes to Black’s score; one touching only White contributes to White’s. A region touching both, or neither, contributes to neither.

That still leaves choices about the treatment of dead stones and the selected repetition rule. Komi, the compensation for Black moving first, also needs to be specified. I want the final ruleset to be internally consistent before calling the game complete.

## What’s next

I’m moving on to the second part of this article and experiment. I will turn this design into a complete Solidity contract. Once the contract is working, the main question will be gas efficiency. Gas measurements will show whether the on-chain version is practical to play.
