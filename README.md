# ✊✋✌️ Rock Paper Scissors - freeCodeCamp Machine Learning Challenge

This project is a solution to the "Rock Paper Scissors" challenge from the **freeCodeCamp Machine Learning with Python** certification.

## 🚀 The Challenge
The goal was to create a program capable of playing Rock-Paper-Scissors against four different bots, each with a unique strategy:
- **Quincy**: Plays a fixed, cyclic sequence.
- **Mrugesh**: Counters based on the most frequent move in your last 10 games.
- **Kris**: Counters your very last move.
- **Abbey**: Uses a Markov-like chain to predict your next move based on pairs of your past moves.

To pass the challenge, the player must achieve a **win rate of at least 60%** in a match of 1,000 games against each bot.

## 🧠 My Solution: Markov Chain (Order 4)
The implementation features a **Markov Chain model of order 4**. Instead of playing randomly or using simple logic, the algorithm:
1. **Tracks History**: Records sequences of the opponent's previous moves.
2. **Builds a Transition Matrix**: Maps specific 4-gram patterns to the most likely next move the opponent will make.
3. **Predicts & Counters**: Based on the current pattern detected, it predicts the opponent's next move and plays the ideal counter-response.

This approach is highly effective because it adapts dynamically to both static patterns (Quincy) and reactive strategies (Abbey, Kris, Mrugesh).

## 📊 Final Performance
| Bot | Win Rate | Requirement |
| :--- | :--- | :--- |
| **Quincy** | **99.7%** | > 60% |
| **Abbey** | **60.9%** | > 60% |
| **Kris** | **87.9%** | > 60% |
| **Mrugesh** | **84.1%** | > 60% |

## 🛠️ How to Run
1. Make sure you have Python installed.
2. Clone the repository.
3. Run the tests using:
   ```bash
   python main.py
   ```
   *Note: You can also run `python test_module.py` for a cleaner unit test output.*

---

*Enjoy beating the bots!* 🤖🎮
