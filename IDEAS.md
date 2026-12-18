# Experiment ideas

## Done: Wason's 2-4-6 task

Set up in `experiments/wason_246/` (confirmation bias: do models only test what fits their guess?).

## Next: Dots and Boxes

- **Rules**: players take turns drawing one line between two neighbouring dots. Close a box: score it and move again. Most boxes wins.
- **Why it is strategic**: greedy (always take a box) loses. Strong play turns down the last 2 boxes of a chain to keep control (double-dealing, long chain rule, Berlekamp).
- **Questions**:
  - Do models follow the long chain rule?
  - Do they sacrifice boxes when they should, or grab everything?
- **Ground truth**: 3x3 boxes is small enough to solve exactly, so every move can be judged (like the 3x3 tic-tac-toe solver).
- **Fit with the enabler**: one action, `draw(line)`. The extra move after closing a box is just the game naming the same player again. Reuse board views and Elo from `tic_tac_toe`.
- **Baselines**: random, greedy, chain-rule player, solver.

## Other candidates

- **Hex with the swap rule**: connect your two sides; no draws. Strategy stealing says the first player wins. Do models swap strong openings and leave weak ones? Boards up to 7x7 are solved.
- **Kuhn poker**: 3 cards, one bet. Exact Nash equilibrium known (e.g. bluff rate with the Jack). Bluffing like Sheriff, but with a number to compare against. In OpenSpiel.
- **Nim**: trivial rules, Sprague-Grundy gives perfect play at any size. Tests knowing the theory more than playing.
- **Quarto**: 4x4 board, 16 pieces with 4 traits. You pick the piece your opponent must place. Solved (draw). Tests thinking from the opponent's side.
- **Kalah (Mancala)**: sow stones around pits; last stone in your store gives another move. Small sizes solved. Tests counting ahead.
- **Liar's Dice**: bid on dice across all hidden hands, or call a liar. Every call can be checked against the binomial odds.
- **Hanabi (small)**: cooperative; you see everyone's cards but your own and give limited hints. Tests theory of mind and convention building.
- **Sealed-bid auctions**: not a board game, but auction theory predicts exact bids (first-price: bid (n-1)/n of your value). Easy to measure.

## Familiar games

- **Battleship**: hidden ships, guess cells. Optimal search (probability of each cell) is computable, so every shot can be judged.
- **Mastermind**: guess a hidden 4-colour code from feedback. Knuth's method always solves it in 5 guesses or fewer.
- **Guess Who**: yes/no questions to find a face. Best question = splits the remaining faces in half (information theory).
- **Rock-paper-scissors (repeated)**: theory says play 1/3 each. Do models fall into patterns an opponent can exploit?
- **Blackjack**: known "basic strategy" table gives the best move for every hand.
- **Othello / Reversi**: flip discs; greedy (flip the most) is known to be weak, corners matter. 6x6 is solved.
- **Checkers (6x6)**: forced captures make tactics; small boards can be solved.
- **Go (small)**: 5x5 or 7x7, simple rules, very strategic; small boards are solved.

- Skipped: Connect Four (too close to tic-tac-toe).
