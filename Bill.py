from datetime import datetime

name = {}
print("Food name or simply say 'done' to exit")
while True:
	key = input("\nFood name: ")
	if key == "done":
		break
	value = float(input("Enter price per unit: "))
	quantity = float(input("Enter quantity: "))
	name[key] = value*quantity

print()
for show in name:
	print(f"{show} = Rs{name[show]}")

print(f"\nTotal = Rs{sum(name.values())}")

filename = "bill_records.txt"
with open(filename, "a") as f:
    f.write("--- Bill generated at " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " ---\n")
    for show in name:
        f.write(f"{show} = Rs{name[show]}\n")
    f.write(f"Total = Rs{sum(name.values())}\n\n")