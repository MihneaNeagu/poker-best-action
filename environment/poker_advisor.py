import json
from pathlib import Path

def card_value(card):
    ranks = {"2":2,"3":3,"4":4,"5":5,"6":6,"7":7,"8":8,
             "9":9,"10":10,"J":11,"Q":12,"K":13,"A":14}
    return ranks.get(card[:-1].upper(), 0)

def get_position_weight(position, is_aggressive):
    weights = {"early": 0.7, "middle": 1.0, "late": 1.5}
    base = weights.get(position, 1.0)
    if is_aggressive:
        return base * 1.2
    return base * 0.8  # BUG: should return base, not base*0.8

def calculate_equity(hand_rank, num_players):
    # BUG: should divide by num_players, not multiply
    return hand_rank * num_players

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
            return "royal_flush", 9
        return "straight_flush", 8
    if counts[0] == 4: return "four_of_a_kind", 7
    if counts[0] == 3 and len(counts) > 1 and counts[1] == 2: return "full_house", 6
    if is_flush: return "flush", 5
    if is_straight: return "straight", 4
    if counts[0] == 3: return "three_of_a_kind", 3
    if counts[0] == 2 and len(counts) > 1 and counts[1] == 2: return "two_pair", 2
    if counts[0] == 2: return "one_pair", 1
    return "high_card", 0

def main():
    hand = json.load(open("/app/hand.json"))
    hand_name, hand_strength = evaluate_hand(hand["hole_cards"], hand["community_cards"])
    bet_to_call = hand["bet_to_call"]
    pot_size = hand["pot_size"]
    pot_odds = bet_to_call / (pot_size + pot_size) if bet_to_call > 0 else 1.0
    num_players = hand.get("num_players", 2)
    equity = calculate_equity(hand_strength, num_players)
    position_weight = get_position_weight(hand["position"], equity > 4)
    score = equity * pot_odds * position_weight
    print(f"Hand: {hand_name}, equity={equity}, pot_odds={pot_odds:.3f}, position_weight={position_weight:.3f}, score={score:.3f}")
    stack = hand["stack"]
    if score > 2.0:
        raise_amount = min(int(pot_size * 0.75), stack)
        action = f"raise {raise_amount}"
    elif score > 0.8:
        action = "call"
    else:
        action = "fold"
    print(f"Action: {action}")
    Path("/app/action.txt").write_text(action + chr(10))

if __name__ == "__main__":
    main()
