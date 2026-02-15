"""
🎲 Number Guessing Game
A fun interactive game where players guess a random number.
Demonstrates loops, conditionals, input validation, and game logic.
"""

import random
from typing import Optional, Tuple


class NumberGuessingGame:
    """
    A number guessing game class that handles game logic and statistics.
    
    Attributes:
        secret_number (int): The random number to guess
        attempts (int): Current number of attempts
        max_attempts (int): Maximum allowed attempts
        lower_bound (int): Minimum possible number
        upper_bound (int): Maximum possible number
    """

    def __init__(self, lower_bound: int = 1, upper_bound: int = 20, max_attempts: int = 10):
        """
        Initialize a new game instance.
        
        Args:
            lower_bound: Minimum number in range (default: 1)
            upper_bound: Maximum number in range (default: 20)
            max_attempts: Maximum attempts allowed (default: 10)
        """
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound
        self.max_attempts = max_attempts
        self.secret_number = random.randint(lower_bound, upper_bound)
        self.attempts = 0
        self.game_over = False
        self.won = False

    def reset(self) -> None:
        """Reset the game with a new secret number."""
        self.secret_number = random.randint(self.lower_bound, self.upper_bound)
        self.attempts = 0
        self.game_over = False
        self.won = False

    def validate_guess(self, guess: str) -> Tuple[bool, Optional[int], str]:
        """
        Validate user's guess input.
        
        Args:
            guess: Raw input string from user
            
        Returns:
            Tuple containing:
            - bool: Whether input is valid
            - Optional[int]: Validated guess number (None if invalid)
            - str: Error message (empty if valid)
        """
        # Remove whitespace
        guess = guess.strip()
        
        # Check if empty
        if not guess:
            return False, None, "Input cannot be empty."
        
        # Try converting to integer
        try:
            num = int(guess)
        except ValueError:
            return False, None, f"'{guess}' is not a valid number."
        
        # Check range
        if not (self.lower_bound <= num <= self.upper_bound):
            return False, None, f"Number must be between {self.lower_bound} and {self.upper_bound}."
        
        return True, num, ""

    def make_guess(self, guess: int) -> Tuple[bool, str]:
        """
        Process a guess and return result.
        
        Args:
            guess: The guessed number
            
        Returns:
            Tuple containing:
            - bool: Whether the guess was correct
            - str: Feedback message
        """
        self.attempts += 1
        
        if guess == self.secret_number:
            self.game_over = True
            self.won = True
            return True, f"🎉 CORRECT! You guessed it in {self.attempts} attempt(s)!"
        
        if self.attempts >= self.max_attempts:
            self.game_over = True
            self.won = False
            return False, f"❌ Game Over! The number was {self.secret_number}."
        
        # Give hint
        if self.secret_number > guess:
            hint = "📈 HIGHER"
        else:
            hint = "📉 LOWER"
        
        remaining = self.max_attempts - self.attempts
        return False, f"{hint} than {guess} | {remaining} attempt(s) remaining"

    def get_hint(self) -> str:
        """Get a hint about the secret number."""
        if self.secret_number % 2 == 0:
            parity = "even"
        else:
            parity = "odd"
        
        if self.secret_number > (self.upper_bound + self.lower_bound) // 2:
            range_hint = "above average"
        else:
            range_hint = "below average"
        
        return f"💡 Hint: The number is {parity} and {range_hint}."


class GameStatistics:
    """
    Track game statistics across multiple rounds.
    
    Attributes:
        games_played (int): Total games played
        games_won (int): Number of games won
        total_attempts (int): Sum of all attempts
        best_score (int): Fewest attempts to win
    """

    def __init__(self):
        """Initialize statistics."""
        self.games_played = 0
        self.games_won = 0
        self.total_attempts = 0
        self.best_score = None

    def update(self, won: bool, attempts: int) -> None:
        """
        Update statistics after a game.
        
        Args:
            won: Whether the player won
            attempts: Number of attempts used
        """
        self.games_played += 1
        
        if won:
            self.games_won += 1
            self.total_attempts += attempts
            
            if self.best_score is None or attempts < self.best_score:
                self.best_score = attempts

    def get_win_rate(self) -> float:
        """Calculate win rate percentage."""
        if self.games_played == 0:
            return 0.0
        return (self.games_won / self.games_played) * 100

    def get_average_attempts(self) -> Optional[float]:
        """Calculate average attempts for won games."""
        if self.games_won == 0:
            return None
        return self.total_attempts / self.games_won

    def display(self) -> None:
        """Display game statistics."""
        print("\n" + "=" * 50)
        print("📊 GAME STATISTICS")
        print("=" * 50)
        print(f"🎮 Games Played: {self.games_played}")
        print(f"🏆 Games Won: {self.games_won}")
        print(f"📈 Win Rate: {self.get_win_rate():.1f}%")
        
        if self.best_score:
            print(f"⭐ Best Score: {self.best_score} attempts")
            
        avg = self.get_average_attempts()
        if avg:
            print(f"📊 Average Attempts (wins): {avg:.1f}")
        
        if self.games_played - self.games_won > 0:
            print(f"💔 Games Lost: {self.games_played - self.games_won}")
        
        print("=" * 50)


def display_welcome() -> None:
    """Display welcome message and game rules."""
    print("=" * 60)
    print("🎲 NUMBER GUESSING GAME 🎲".center(60))
    print("=" * 60)
    print("\n📋 RULES:")
    print("• I'm thinking of a number between 1 and 20")
    print("• You have 10 attempts to guess it")
    print("• After each guess, I'll tell you if it's higher or lower")
    print("• Try to guess in as few attempts as possible!")
    print("• You can ask for hints during the game")
    print("=" * 60)


def get_user_choice(prompt: str, valid_options: list) -> str:
    """
    Get and validate user choice from a list of options.
    
    Args:
        prompt: Input prompt to display
        valid_options: List of valid options
        
    Returns:
        str: Validated user choice
    """
    while True:
        choice = input(prompt).strip().lower()
        
        if choice in valid_options:
            return choice
        
        print(f"⚠️  Please enter one of: {', '.join(valid_options)}")


def play_single_game(game: NumberGuessingGame, stats: GameStatistics) -> None:
    """
    Play a single round of the game.
    
    Args:
        game: NumberGuessingGame instance
        stats: GameStatistics instance
    """
    print(f"\n🎯 Round #{stats.games_played + 1}")
    print("-" * 40)
    
    game.reset()
    
    while not game.game_over:
        # Show hint option after 3 attempts
        if game.attempts == 3 and not game.game_over:
            choice = get_user_choice("💡 Need a hint? (y/n): ", ['y', 'yes', 'n', 'no'])
            if choice in ['y', 'yes']:
                print(game.get_hint())
        
        # Get user guess
        while True:
            guess_input = input(f"\n🔢 Guess #{game.attempts + 1}: ").strip()
            is_valid, guess, error_msg = game.validate_guess(guess_input)
            
            if is_valid:
                break
            print(f"⚠️  {error_msg}")
        
        # Process guess
        correct, message = game.make_guess(guess)
        print(message)
    
    # Update statistics
    stats.update(game.won, game.attempts)
    
    if game.won:
        if game.attempts == stats.best_score:
            print("🎖️  NEW RECORD! Best score!")


def main():
    """Main game loop."""
    display_welcome()
    
    # Initialize game components
    game = NumberGuessingGame()
    stats = GameStatistics()
    
    while True:
        # Play a game
        play_single_game(game, stats)
        
        # Show statistics
        stats.display()
        
        # Ask to play again
        choice = get_user_choice("\n🔄 Play again? (y/n): ", ['y', 'yes', 'n', 'no'])
        if choice in ['n', 'no']:
            break
        
        print("\n" + "=" * 60)
    
    # Farewell message
    print("\n" + "=" * 60)
    print("👋 Thanks for playing! Final Statistics:")
    stats.display()
    print("\n🎮 See you next time!")
    print("=" * 60)


if __name__ == "__main__":
    main()