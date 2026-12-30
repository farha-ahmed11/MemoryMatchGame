from game.player import Player
from game.game import MemoryGame
from managers.score_manager import ScoreManager
from game.game_result import GameResult
from managers.leaderboard_manager import LeaderboardManager

player = Player("Farha")
game = MemoryGame(player, "easy")

print("Player:", game.player.name)
print("Difficulty:", game.difficulty)
print("Total pairs:", game.total_pairs)
print("Total cards:", len(game.cards))

print("\nShuffled cards:")
for card in game.cards:
    print(f"Card ID: {card.card_id}, Value: {card.value}")


# Find two cards with the same value
first_card = game.cards[0]
second_card = next(
    card for card in game.cards[1:]
    if card.value == first_card.value
)

print("\nSelecting two matching cards:")

game.select_card(first_card.card_id)
game.select_card(second_card.card_id)

print("First card:", first_card.value)
print("Second card:", second_card.value)

result = game.check_match()

print("Match result:", result)
print("Matched pairs:", game.matched_pairs)
print("Attempts:", game.attempts)

# Find two cards with different values
first_card = next(
    card for card in game.cards
    if not card.is_matched
)

second_card = next(
    card for card in game.cards
    if not card.is_matched and card.value != first_card.value
)

print("\nSelecting two non-matching cards:")

game.select_card(first_card.card_id)
game.select_card(second_card.card_id)

result = game.check_match()

print("First card:", first_card.value)
print("Second card:", second_card.value)
print("Match result:", result)
print("Matched pairs:", game.matched_pairs)
print("Attempts:", game.attempts)

game.hide_unmatched_cards()

print("First card revealed:", first_card.is_revealed)
print("Second card revealed:", second_card.is_revealed)


# Complete all remaining pairs
print("\nCompleting the remaining pairs:")

for card in game.cards:
    if not card.is_matched:
        matching_card = next(
            other_card for other_card in game.cards
            if other_card.value == card.value
            and other_card.card_id != card.card_id
            and not other_card.is_matched
        )

        game.select_card(card.card_id)
        game.select_card(matching_card.card_id)
        game.check_match()

print("Matched pairs:", game.matched_pairs)
print("Game over:", game.is_game_over())
print("Elapsed time:", game.get_elapsed_time())




# Calculate final score
score = ScoreManager.calculate_score(game)

print("\nFinal Score:", score)

# Create game result
game_result = GameResult(game, score)

print("\nGame Result:")
print(game_result.to_dict())



# Save result to leaderboard
# Create a clean leaderboard for testing
leaderboard = LeaderboardManager("data/standalone_test_leaderboard.json")
leaderboard.save_results([])

leaderboard.add_result(game_result.to_dict())

print("\nLeaderboard:")
print(leaderboard.get_leaderboard("easy"))


# Add more game results
test_results = [
    {
        "player_name": "Ahmed",
        "difficulty": "easy",
        "score": 520,
        "elapsed_time": 40,
        "attempts": 9,
        "matched_pairs": 6
    },
    {
        "player_name": "Sara",
        "difficulty": "easy",
        "score": 650,
        "elapsed_time": 20,
        "attempts": 7,
        "matched_pairs": 6
    },
    {
        "player_name": "Farha",
        "difficulty": "medium",
        "score": 950,
        "elapsed_time": 50,
        "attempts": 11,
        "matched_pairs": 8
    },
    {
        "player_name": "Sara",
        "difficulty": "medium",
        "score": 800,
        "elapsed_time": 60,
        "attempts": 12,
        "matched_pairs": 8
    },
    {
        "player_name": "Ahmed",
        "difficulty": "hard",
        "score": 1700,
        "elapsed_time": 80,
        "attempts": 16,
        "matched_pairs": 12
    },
    {
        "player_name": "Farha",
        "difficulty": "hard",
        "score": 1500,
        "elapsed_time": 100,
        "attempts": 18,
        "matched_pairs": 12
    },
    {
    "player_name": "Mona",
    "difficulty": "easy",
    "score": 600,
    "elapsed_time": 30,
    "attempts": 8,
    "matched_pairs": 6
    },
    {
    "player_name": "Omar",
    "difficulty": "easy",
    "score": 600,
    "elapsed_time": 20,
    "attempts": 10,
    "matched_pairs": 6
    },
    {
    "player_name": "Ali",
    "difficulty": "easy",
    "score": 600,
    "elapsed_time": 20,
    "attempts": 7,
    "matched_pairs": 6
},
{
    "player_name": "Nour",
    "difficulty": "easy",
    "score": 600,
    "elapsed_time": 20,
    "attempts": 9,
    "matched_pairs": 6
}
    ]

for result in test_results:
    leaderboard.add_result(result)
    
# Add invalid results for testing
invalid_results = [
    {
        "player_name": "Test1",
        "difficulty": "easy",
        "score": -100,
        "elapsed_time": 20,
        "attempts": 5
    },
    {
        "player_name": "Test2",
        "difficulty": "impossible",
        "score": 500,
        "elapsed_time": 20,
        "attempts": 5
    }
]

for result in invalid_results:
    leaderboard.add_result(result)
    
print("\nEASY LEADERBOARD:")
print(leaderboard.get_leaderboard("easy"))

print("\nMEDIUM LEADERBOARD:")
print(leaderboard.get_leaderboard("medium"))

print("\nHARD LEADERBOARD:")
print(leaderboard.get_leaderboard("hard"))
