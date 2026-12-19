def total(expenses):
   return sum(expenses)


def main():
   expenses = []
   prompt = "1 add, 2 total, 0 exit: "

   while True:
      choice = input(prompt).strip()
      if choice == "0":
         break
      if choice == "1":
         amount = int(input("Cents: ").strip())
         expenses.append(amount)
      elif choice == "2":
         print(total(expenses))


if __name__ == "__main__":
   main()
