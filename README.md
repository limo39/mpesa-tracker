# M-Pesa Single Transaction Tracker

A simple Python calculator that tracks how money flows through a chain of people via M-Pesa transfers, accounting for transaction costs at each step.

## How It Works

When you send money through M-Pesa, each transfer incurs a transaction cost. This calculator simulates a scenario where:

1. Person 1 receives an initial amount
2. They deduct the M-Pesa transaction cost and send the remainder to Person 2
3. Person 2 receives that amount, deducts the cost, and sends to Person 3
4. This continues until the amount drops below a minimum threshold (default: KSH 100)

The calculator counts how many people can participate in this chain.

## Example

Starting with KSH 5000:
- Person 1: Receives 5000 → Cost 57 → Sends 4943
- Person 2: Receives 4943 → Cost 57 → Sends 4886
- Person 3: Receives 4886 → Cost 57 → Sends 4829
- ... continues until amount < 100

## Usage

Run the script:
```bash
python mpesa_calculator.py
```

You'll be prompted to enter:
- **Amount to track**: The starting amount in KES
- **Minimum threshold**: The minimum amount to maintain (default: 100)

## Output

The calculator displays:
- Total number of recipients
- Final amount remaining
- Total transaction costs
- Detailed breakdown of each person's transaction

## M-Pesa Transaction Costs

Costs vary based on the amount being sent:
- KES 0-100: Free
- KES 101-500: 7
- KES 501-1000: 13
- KES 1001-1500: 23
- KES 1501-2500: 33
- And more for higher amounts...

## Requirements

- Python 3.x
- No external dependencies

## License

Open source
