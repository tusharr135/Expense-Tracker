# 💰 Expense Tracker

A simple and user-friendly command-line application to track your daily expenses and manage your spending efficiently.

## Features

✅ **Add Expenses** - Record new expenses with date, category, description, and amount  
✅ **View All Expenses** - Display all recorded expenses in a formatted table  
✅ **View Total Expenses** - Calculate and display the total amount spent  
✅ **Input Validation** - Ensures data integrity with proper error handling  
✅ **User-Friendly Interface** - Clean, organized menu with visual feedback  

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only standard library)

## Installation

1. Clone or download this project
2. Navigate to the project directory:
   ```bash
   cd "mini project expence tracker"
   ```

## Usage

Run the application:
```bash
python main.py
```

### Menu Options

1. **Add an Expense** - Enter date, category, description, and amount
2. **View All Expenses** - See all recorded expenses in a table format
3. **View Total Expenses** - Display the total amount spent
4. **Exit** - Close the application

### Example Workflow

```
========================================
   WELCOME TO EXPENSE TRACKER 💰
========================================

========================================
          EXPENSE TRACKER MENU
========================================
1. Add an expense
2. View all expenses
3. View total expenses
4. Exit
========================================
Enter your choice (1-4): 1
Enter date of expense (e.g., 31-05-2026): 31-05-2026
Enter category (food/travel/car/book/mobile/laptop): food
Enter description/details: Lunch at cafe
Enter amount spent (in rupees): 250
✓ Expense added successfully!
```

## Supported Categories

- Food
- Travel
- Car
- Book
- Mobile
- Laptop
- Any custom category

## Data Storage

Currently, expenses are stored in memory during the session. They will be lost when the program exits. For persistent storage, consider upgrading to save data in a file (JSON, CSV, or database).

## Error Handling

The application includes:
- ✓ Input validation for all fields
- ✓ Amount validation (must be positive)
- ✓ Exception handling for unexpected errors
- ✓ Keyboard interrupt handling (Ctrl+C)

## Future Enhancements

- 💾 Save expenses to a file
- 📊 Generate expense reports and charts
- 🔍 Filter expenses by category or date range
- 📈 View spending trends
- 🗑️ Delete or edit existing expenses
- 💾 Export to CSV/PDF

## Author

Created as a mini-project for Python learning course

## License

Free to use and modify

---

**Enjoy tracking your expenses! 💸**
