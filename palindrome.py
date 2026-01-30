def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def palindrome_numbers(limit):
    palindromes = []
    for i in range(1, limit + 1):
        if str(i) == str(i)[::-1]:
            palindromes.append(i)
    return palindromes

def main():
    print("Palindrome Program")
    print("1. Check if text is palindrome")
    print("2. Generate palindrome numbers")
    
    choice = input("Choose option (1 or 2): ")
    
    if choice == '1':
        text = input("Enter text to check: ")
        if is_palindrome(text):
            print(f"'{text}' is a palindrome!")
        else:
            print(f"'{text}' is not a palindrome.")
    
    elif choice == '2':
        try:
            limit = int(input("Enter limit for palindrome numbers: "))
            palindromes = palindrome_numbers(limit)
            print(f"Palindrome numbers up to {limit}: {palindromes}")
        except ValueError:
            print("Invalid input! Please enter a number.")
    
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()