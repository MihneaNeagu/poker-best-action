# Poker Best Action

A poker advisor script is located at `/app/poker_advisor.py`. It reads a poker hand scenario from `/app/hand.json` and is supposed to recommend the best action (fold, call, or raise) based on:

- The strength of your hand (hole cards + community cards)
- Your position at the table (early, middle, late)
- The pot odds (ratio of the bet to call vs the total pot)

However, the script contains bugs that cause it to recommend incorrect actions.

Your job is to fix the script so that it correctly recommends the best action and writes it to `/app/action.txt` in the following format:

- `fold` — if the hand is not worth playing
- `call` — if the hand is marginal
- `raise <amount>` — if the hand is strong (e.g., `raise 150`)

## Input
The hand scenario is provided in `/app/hand.json` with the following fields:
- `hole_cards`: Your two private cards
- `community_cards`: The shared cards on the table
- `pot_size`: Current size of the pot
- `bet_to_call`: Amount needed to call
- `position`: Your table position (`early`, `middle`, or `late`)
- `stack`: Your remaining chips

## Output
Write the recommended action to `/app/action.txt`.

Run the script with:
```
python /app/poker_advisor.py
```
