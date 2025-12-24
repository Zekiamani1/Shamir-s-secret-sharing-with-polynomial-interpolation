from shamir_secret_sharing import ShamirSecretSharing
from typing import List, Tuple


def create_new_secret():
    print("\nCREATE NEW SECRET AND KEYS")
    # Get secret
    while True:
        try:
            secret = float(input("\nEnter the secret (a number): "))
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")
    
    # Get N and k 
    while True:
        try:
            n = int(input("Enter the number of keys to be made (N): "))
            if n < 2:
                print("N must be at least 2!")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")
    
    while True:
        try:
            k = int(input(f"Enter the minimum number of keys to decode (k, must be ≤ {n}): "))
            if k < 2:
                print("k must be at least 2!")
                continue
            if k > n:
                print(f"k cannot be greater than N ({n})!")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")  
    # generate keys
    shares = ShamirSecretSharing.generate_keys(secret, n, k)
    # show keys
    print("\nkeys:")
    print("-" * 70)
    for i, (x, y) in enumerate(shares, 1):
        print(f"  Key {i}: (x={x}, y={y})")
    print("-" * 70)    

def decode_keys():
    print("\nDECODE KEYS")
    # get k
    while True:
        try:
            k = int(input("\nEnter the number of keys you have: "))
            if k < 2:
                print("You need at least 2 keys to decode!")
                continue
            break
        except ValueError:
            print("Invalid input! Please enter a valid number.")
    # Get keys
    keys: List[Tuple[float, float]] = []
    print(f"\nEnter {k} keys (format: x y)")
    for i in range(k):
        while True:
            try:
                key_input = input(f"  Key {i+1} (x y): ").strip().split()
                if len(key_input) != 2:
                    print("    Invalid format! Please enter two numbers separated by space.")
                    continue
                x, y = float(key_input[0]), float(key_input[1])
                keys.append((x, y))
                break
            except ValueError:
                print("    Invalid input! Please enter valid numbers.")
    
    try:
        # calculate secret based on keys
        secret = ShamirSecretSharing.reconstruct_secret(keys)
        
        # show secret
        print(f"\nThe secret is: {secret}")
        
    except Exception as e:
        print(f"\nError: Failed to decode secret!")
        print(f"Details: {str(e)}")


def show_menu():
    print("SHAMIR SECRET SHARING")
    print("\nMenu:")
    print("  1. Create new secret and keys")
    print("  2. Decode keys")
    print("  3. Exit\n")

def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice (1-3): ").strip()
        if choice == "1":
            create_new_secret()
        elif choice == "2":
            decode_keys()
        elif choice == "3":
            print("\n" + "=" * 70)
            print("Thank you for using Shamir Secret Sharing!")
            print("=" * 70)
            break
        else:
            print("\nInvalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
