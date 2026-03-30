import json
from pathlib import Path

HAND_RANKINGS = {
    "high_card": 0,
    "one_pair": 1,
    "two_pair": 2,
    "three_of_a_kind": 3,
    "straight": 4,
    "flush": 5,
    "full_house": 6,
    "four_of_a_kind": 7,
    "straight_flush": 8,
    "royal_flush": 9,
}

POSITION_MULTIPLIERS = {
    "early": 0.7,
    "middle": 1.0,
    "late": 1.5,
}

def card_value(card):
    ranks = {'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,
             '9':9,'10':10,'J':11,'Q':12,'K':13,'A':14}
    return ranks.get(card[:-1], 0)

def evaluate_hand(hole_cards, community_cards):
    all_cards = hole_cards + community_cards
    ranks = sorted([card_value(c) for c in all_cards], reverse=True)
    suits = [c[-1] for c in all_cards]
    is_flush = any(suits.count(s) >= 5 for s in set(suits))
    unique_ranks = sorted(set(ranks), reverse=True)
    is_straight = any(
        unique_ranks[i] - unique_ranks[i+4] == 4 and len(unique_ranks[i:i+5]) == 5
        for i in range(len(unique_ranks)-4)
    )
    rank_counts = {r: ranks.count(r) for r in set(ranks)}
    counts = sorted(rank_counts.values(), reverse=True)
    if is_straight and is_flush:
        if 14 in ranks and 13 in ranks:
            return "royal_flush"
        return "straight_flush"
    if counts[0] == 4:
        return "four_of_a_kind"
    if counts[0] == 3 and counts[1] == 2:
        return "full_house"
    if is_flush:
        return "flush"
    if is_straight:
        return "straight"
    if counts[0] == 3:
        return "three_of_a_kind"
    if counts[0] == 2 and counts[1] == 2:
        return "two_pair"
    if counts[0] == 2:
        return "one_pair"
    return "high_card"

def calculate_pot_odds(pot_size, bet_to_call):
    if bet_to_call == 0:
        return 1.0
    return bet_to_call / (pot_size + bet_to_call)

def decide_action(hand_strength, pot_odds, position_multiplier, stack, pot_size):
    score = hand_strength * position_multiplier * pot_odds
    if score > 2.0:
        raise_amount = min(int(pot_size * 0.75), stack)
        return f"raise {raise_amount}"
    elif score > 1.0:
        return "call"
    else:
        return "fold"

def main():
    hand_path = Path("/app/hand.json")
    with open(hand_path) as f:
        hand = json.load(f)
    hole_cards = hand["hole_cards"]
    community_cards = hand["community_cards"]
    pot_size = hand["pot_size"]
    bet_to_call = hand["bet_to_call"]
    position = hand["position"]
    stack = hand["stack"]
    hand_name = evaluate_hand(hole_cards, community_cards)
    hand_strength = HAND_RANKINGS[hand_name]
    pot_odds = calculate_pot_odds(pot_size, bet_to_call)
    position_multiplier = POSITION_MULTIPLIERS[position]
    action = decide_action(hand_strength, pot_odds, position_multiplier, stack, pot_size)
    print(f"Recommended action: {action}")
    output_path = Path("/app/action.txt")
    output_path.parent.mkdir(exist_ok=True, parents=True)
    with open(output_path, "w") as f:
        f.write(action + "\n")

if __name__ == "__main__":
    main()
