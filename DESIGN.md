# Design — tiny checkers engine

## Board and moves
The board is the 32 dark squares, index = rank*4 + (file − rank%2)//2,
as a list of 32 ints (0 empty, 1/−1 man, 2/−2 king).
Step and jump tables are built once at import. A move is a packed int
(from | to<<5 | crown<<10) plus a bitmask of captured squares.
Multi-jumps recurse in the referee's exact order; crowning ends the
move; captures are compulsory. The generator was checked move-for-move
against the kit env referee on hundreds of positions, zero mismatches.

## Move ordering
TT move first, then captures by pieces taken (crowning breaks ties),
then the killer move, then quiet moves. Ordering is where the budget
is won: capture-first roughly doubles the depth reached at 15,000 nodes.

## Search
Iterative-deepening negamax under a fixed node budget, never a clock:
each iteration after the first stops at the budget, and the last
completed iteration's move stands. Quiescence keeps searching while a
capture is available at depth 0. A transposition table keyed by (board,
side, quiet-ply count) stores mate scores adjusted by ply, so faster
wins score higher — the tiebreak that buys spare plies. One killer move
is kept per ply. Root moves are searched with a full window: a narrow
root window once returned a loose bound that the sort mistook for an
exact score and cost a full man in an early trial.

## Evaluation
Man 100, king 175, piece-square tables for men (advancement, centre,
back-rank guard) and kings (centralisation), plus endgame scaling that
magnifies a material lead as pieces leave (mat*(24−pieces)//96). The
king sits above the house's 130 because a king dominates the endgames
this ladder reaches; picked by self-play.

## Budget and determinism
main.py is 4,060 bytes; the whole tree stays under 8,192. A worst-case
move costs ~0.3 s at the 15,000-node budget, so a trial stays well
inside its 360 s clock. No wall clock or unseeded randomness, so a
replay reproduces the trial's moves byte for byte.
