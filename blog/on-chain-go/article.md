# What If We Built a 100% On-Chain Go Game on Ethereum? (P. 1)

Original publication announced: 2026-10-09 (author's public announcement; Medium timestamp unverified).

Interactive companion — migration draft. Original: https://coinsbench.com/what-if-we-built-a-100-on-chain-go-game-on-ethereum-p-1-3aeb21ecc3dd

## The rules to understand

A Go implementation must account for legal placement, connected groups, distinct liberties, capture, suicide, repetition and the end of play. The original research considers a 19 × 19 board and a provisional stone-count scoring rule.

## Board and turns

The original proposal computes neighboring point indices arithmetically rather than looking them up in storage. Select an intersection to inspect its index, row, column and valid neighbors.

## Groups and liberties

A group is a connected set of same-color stones. Its liberties are unique adjacent empty intersections, not a sum that counts shared points twice.

## Captures and suicide

A move can connect friendly groups and remove an opposing group in the same operation. The resulting board must be checked for liberties after captures.

## Gas Efficiency of the move

The article proposes simulating a move with eth_call before submitting a transaction, while keeping the contract responsible for validating the actual transaction. The demos here do not measure gas.

## Ko

The simple-ko rule compares the candidate board with the position immediately before the opponent's last action.

## Passing and scoring

The research distinguishes provisional stone counting from area scoring. Compare the two totals on a small sample board.

## What’s next

The next stage of the research is a complete Solidity implementation and measured gas benchmarks.
