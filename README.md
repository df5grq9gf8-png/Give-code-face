1. What I recognise and what chnaged
    The app has my three branches, the 1% rates, the 1 cedi network charge and the amount > 0 check. The text boxes and button have replaced unput() and print() and the logic is now JavaScript.
2. Different answers?
    No. I ran the same five test in Thonny and in the app and the program output was identical each time. THe only differnce was in the large numbers which showed 6.00 rather than 6.0
3. What the AI added
    Rules list and colours
4. Who could use it
    Ghanaian students checking the fees prior to sending the money

APP LINK:
 https://claude.ai/artifact/TnpyLkukULPsvkTKkVQKWm

Ekow Lindsay
Cohort D
Test table:
## Test table

| Test | Amount | Network | Python output (Thonny) | App output | Match? |
|---|---|---|---|---|---|
| Normal amount, other network | 500 | yes | Your fee is 6.0 and your total is: 506.0 | Your fee is 6.0 and your total is: 506.0 | Yes |
| Over 1,000 | 2000 | no | Your fee is 30.0 and your total is: 2030.0 | Your fee is 30.0 and your total is: 2030.0 | Yes |
| Boundary value (exactly 1,000) | 1000 | Yes | Your fee is 11.0 and your total is: 1011.0 | Your fee is 11.0 and your total is: 1011.0 | Yes|
| Bad input: negative | -5 | no | Invalid amount | Invalid amount | Yes |
| Bad input: zero | 0 | yes | Invalid amount | Invalid amount | Yes |

## How to run main.py

You need Python 3 installed.

**Option 1: Thonny**
1. Open `main.py` in Thonny.
2. Click the green **Run** button (or press F5).
3. Type a transfer amount and press Enter.
4. Type Yes or No for the network question and press Enter.

**Option 2: Terminal**
1. Open a terminal in the folder that contains `main.py`.
2. Run:
   ```
   python3 main.py
   ```
   (On Windows, use `python main.py` instead.)
3. Answer the two questions when asked.