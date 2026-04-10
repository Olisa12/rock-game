import unittest
from unittest.mock import patch

import game


class TestPlayGame(unittest.TestCase):
    def test_user_wins_round(self):
        # Name, move, then exit after one round.
        user_inputs = ["Alice", "rock", "no"]

        with patch("builtins.input", side_effect=user_inputs), patch(
            "random.choice", return_value="scissors"
        ), patch("builtins.print") as mock_print:
            game.play_game()

        printed = [args[0] for args, _ in mock_print.call_args_list]
        self.assertIn("Congratulations, Alice! You win!", printed)
        self.assertIn("Goodbye, Alice! Thanks for playing!", printed)

    def test_invalid_choice_then_valid_choice(self):
        # First move is invalid, second move is valid.
        user_inputs = ["Bob", "banana", "paper", "no"]

        with patch("builtins.input", side_effect=user_inputs), patch(
            "random.choice", return_value="rock"
        ), patch("builtins.print") as mock_print:
            game.play_game()

        printed = [args[0] for args, _ in mock_print.call_args_list]
        self.assertIn("Invalid choice. Please try again.", printed)
        self.assertIn("Congratulations, Bob! You win!", printed)

    def test_tie_round(self):
        # User and computer choose the same move.
        user_inputs = ["Chris", "scissors", "no"]

        with patch("builtins.input", side_effect=user_inputs), patch(
            "random.choice", return_value="scissors"
        ), patch("builtins.print") as mock_print:
            game.play_game()

        printed = [args[0] for args, _ in mock_print.call_args_list]
        self.assertIn("It's a tie!", printed)
        self.assertIn("Goodbye, Chris! Thanks for playing!", printed)

    def test_user_loses_round(self):
        # User chooses a move that loses to the computer.
        user_inputs = ["Dana", "rock", "no"]

        with patch("builtins.input", side_effect=user_inputs), patch(
            "random.choice", return_value="paper"
        ), patch("builtins.print") as mock_print:
            game.play_game()

        printed = [args[0] for args, _ in mock_print.call_args_list]
        self.assertIn("Sorry, Dana. You lose!", printed)
        self.assertIn("Goodbye, Dana! Thanks for playing!", printed)

    def test_replay_starts_second_round(self):
        # First round replays, second round exits.
        user_inputs = ["Evan", "rock", "yes", "Evan", "paper", "no"]

        with patch("builtins.input", side_effect=user_inputs), patch(
            "random.choice", side_effect=["scissors", "rock"]
        ), patch("builtins.print") as mock_print:
            game.play_game()

        printed = [args[0] for args, _ in mock_print.call_args_list]
        self.assertEqual(printed.count("Welcome to Rock, Paper, Scissors!"), 2)
        self.assertEqual(printed.count("Congratulations, Evan! You win!"), 2)
        self.assertIn("Goodbye, Evan! Thanks for playing!", printed)


if __name__ == "__main__":
    unittest.main()
