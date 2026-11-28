while True:
  print("1. Add")
  print("2. Subtract")
  print("3. Multiply")
  print("4. Divide")
  print("0. Exit")
  choice = input("Choose an option: ")

  # For choices 1-4: read the numbers and calculate the result
  if choice == "0":
    break
  elif choice in ["1", "2", "3", "4"]:
    a = float(input())
    b = float(input())

    if choice == "1":
      print(a + b)
    elif choice == "2":
      print(a - b)
    elif choice == "3":
      print(a * b)
    elif choice == "4":
      if b != 0:
        print(a / b)
      else:
        print("Cannot divide by zero")
