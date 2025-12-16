class MPesaCalculator:
    """
    Tracks a single M-Pesa transaction and counts how many people can receive money
    before the balance drops below a minimum threshold, accounting for transaction costs.
    """
    
    # M-Pesa transaction costs (in KES) - sending money rates
    TRANSACTION_COSTS = {
        (0, 49): 0,
        (50, 100): 0,
        (101, 500): 7,
        (501, 1000): 13,
        (1001, 1500): 23,
        (1501, 2500): 33,
        (2501, 3500): 53,
        (3501, 5000): 57,
        (5001, 7500): 78,
        (7501, 10000): 90,
        (10001, 15000): 100,
        (15001, 20000): 105,
        (20001, 35000): 105,
        (35001, 50000): 108,
        (50001, 2500000): 108,
    }
    
    def get_transaction_cost(self, amount):
        """Calculate transaction cost based on amount"""
        for (min_amt, max_amt), cost in self.TRANSACTION_COSTS.items():
            if min_amt <= amount <= max_amt:
                return cost
        return 0
    
    def track_single_transaction(self, initial_amount, min_balance_threshold=100):
        """
        Track a single transaction where each person receives the full amount
        minus transaction cost, then passes it to the next person.
        
        Args:
            initial_amount: Starting amount for this transaction
            min_balance_threshold: Minimum balance to maintain (default 100)
            
        Returns:
            dict with recipient count and detailed breakdown
        """
        if initial_amount <= min_balance_threshold:
            return {
                'success': False,
                'error': f'Initial amount must be above KSH {min_balance_threshold}',
                'initial_amount': initial_amount
            }
        
        max_recipients = 0
        current_amount = initial_amount
        distribution_details = []
        
        # Simulate sending money to recipients one by one
        while current_amount > min_balance_threshold:
            cost = self.get_transaction_cost(current_amount)
            amount_received = current_amount - cost
            
            # Check if amount received is above threshold
            if amount_received >= min_balance_threshold:
                max_recipients += 1
                distribution_details.append({
                    'recipient_number': max_recipients,
                    'amount_received': current_amount,
                    'transaction_cost': cost,
                    'amount_to_send': amount_received
                })
                current_amount = amount_received
            else:
                break
        
        return {
            'success': True,
            'initial_amount': initial_amount,
            'max_recipients': max_recipients,
            'final_amount': current_amount,
            'min_threshold': min_balance_threshold,
            'total_cost': initial_amount - current_amount,
            'distribution_details': distribution_details
        }


# Example usage
if __name__ == "__main__":
    print("=" * 70)
    print("M-PESA SINGLE TRANSACTION TRACKER")
    print("=" * 70)
    
    try:
        initial_amount = int(input("\nEnter the amount to track (KES): "))
        min_threshold = int(input("Enter minimum threshold (default 100): ") or "100")
        
        calc = MPesaCalculator()
        result = calc.track_single_transaction(initial_amount=initial_amount, min_balance_threshold=min_threshold)
        
        if result['success']:
            print(f"\n{'=' * 70}")
            print(f"Initial Amount: KES {result['initial_amount']:,}")
            print(f"Maximum Recipients: {result['max_recipients']}")
            print(f"Final Amount: KES {result['final_amount']:,}")
            print(f"Total Cost: KES {result['total_cost']:,}")
            print(f"Minimum Threshold: KES {result['min_threshold']:,}\n")
            
            print("Transaction Chain:")
            for detail in result['distribution_details']:
                print(f"  Person {detail['recipient_number']}: "
                      f"Receives KES {detail['amount_received']:,} → "
                      f"Cost: KES {detail['transaction_cost']} → "
                      f"Sends KES {detail['amount_to_send']:,}")
            print(f"{'=' * 70}")
        else:
            print(f"\nError: {result['error']}")
    except ValueError:
        print("Error: Please enter valid numbers")
