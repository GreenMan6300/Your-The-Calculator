#Your The Calculator#
#Coded by GreenMan6300 on Windows 11#
#Created by GreenMan6300 or just GreenMan#

#Libraries#
import random

#Variables#
AppName = "Your The Calculator"
Version = "0.5"
#Gamemode selection#
Select1 = "1"
Select2 = "2"
#Your The Calculator selection#
YTCalcSelect1 = "1"
YTCalcSelect2 = "2"
YTCalcSelect3 = "3"
YTCalcSelect4 = "4"
#The Calculator selection#
TCalcSelect1 = "1"
TCalcSelect2 = "2"
TCalcSelect3 = "3"
TCalcSelect4 = "4"

#The Script#
print(f"Welcome to the {AppName}!")
print(f"Version: {Version}")
print("")
print("Select a Gamemode:")
print("1 = Your The Calculator [Normal Game]")
print("2 = The Calculator")
print("")

Selected = input("Type in the number of the Gamemode: ")[:1]

if Selected == Select1:
	print("Selected Your The Calculator")
	print("Select a Math operator first")
	print("")
	print("1 = Addition")
	print("2 = Subtraction")
	print("3 = Multiply")
	print("4 = Divide [It uses Float. This is the hardest Math operator]")
	print("")
	YTCalcSelected = input("Type in the number of a Math operator: ")[:1]

	if YTCalcSelected == YTCalcSelect1:
		print("Selected Addition")
		print("---------------------------------------------------------------")
		while True:
			Add1 = random.randint(1,150)
			Add2 = random.randint(1,150)
			print("The first number picked was", Add1)
			print("The second number picked was", Add2)
			AddAnswer = Add1 + Add2
			print("")
			AddSelected = int(input("Type in the answer: "))
			print("----------------------------")
			if AddSelected == AddAnswer:
				print(f"The answer is {AddAnswer}! Congratulations! You win")
			else:
				print(f"The answer actually is {AddAnswer}. You Lost. Try again!")
			print("")
			input("Press enter/return to Restart")
			print("---------------------------------------------------------------")
	elif YTCalcSelected == YTCalcSelect2:
		print("Selected Subtraction")
		print("---------------------------------------------------------------")
		while True:
			Sub1 = random.randint(1,150)
			Sub2 = random.randint(1,150)
			print("The first number picked was", Sub1)
			print("The second number picked was", Sub2)
			SubAnswer = Sub1 - Sub2
			print("")
			SubSelected = int(input("Type in the answer: "))
			print("----------------------------")
			if SubSelected == SubAnswer:
				print(f"The answer is {SubAnswer}! Congratulations! You win")
			else:
				print(f"The answer actually is {SubAnswer}. You Lost. Try again!")
			print("")
			input("Press enter/return to Restart")
			print("---------------------------------------------------------------")
	elif YTCalcSelected == YTCalcSelect3:
		print("Selected Multiply")
		print("---------------------------------------------------------------")
		while True:
			Mul1 = random.randint(1,125)
			Mul2 = random.randint(1,125)
			print("The first number picked was", Mul1)
			print("The second number picked was", Mul2)
			MulAnswer = Mul1 * Mul2
			print("")
			MulSelected = int(input("Type in the answer: "))
			print("----------------------------")
			if MulSelected == MulAnswer:
				print(f"The answer is {MulAnswer}! Congratulations! You win")
			else:
				print(f"The answer is {MulAnswer}. You Lost. Try again!")
			print("")
			input("Press enter/return to Restart")
			print("---------------------------------------------------------------")
	elif YTCalcSelected == YTCalcSelect4:
		print("Selected Divide")
		print("---------------------------------------------------------------")
		while True:
			Div1 = random.randint(1,100)
			Div2 = random.randint(1,100)
			print("The first number picked was", Div1)
			print("The second number picked was", Div2)
			DivAnswer = Div1 / Div2
			print("")
			DivSelected = float(input("Type in the answer: "))
			print("----------------------------")
			if DivSelected == DivAnswer:
				print(f"The answer is {DivAnswer}! Congratulations! You win")
			else:
				print(f"The answer is {DivAnswer}. You Lost. Try again!")
			print("")
			input("Press enter/return to Restart")
			print("---------------------------------------------------------------")
elif Selected == Select2:
	print("Selected The Calculator")
	print("Select a Math operator first")
	print("")
	print("1 = Addition")
	print("2 = Subtraction")
	print("3 = Multiply")
	print("4 = Divide [It uses Float. This is the hardest Math operator]")
	print("")
	TCalcSelected = input("Type in the number of a Math operator: ")[:1]

	if TCalcSelected == TCalcSelect1:
		print("Selected Addition")
		print("---------------------------------------------------------------")
		while True:
			Add1 = int(input("Type in the first number: "))
			Add2 = int(input("Type in the second number: "))
			AddAnswer = Add1 + Add2
			print("")
			AddSelected = int(input("Type in the answer: "))
			print("----------------------------")
			if AddSelected == AddAnswer:
				print(f"The answer is {AddAnswer}! Congratulations! You win")
			else:
				print(f"The answer actually is {AddAnswer}. You Lost. Try again!")
			print("")
			input("Press enter/return to Restart")
			print("---------------------------------------------------------------")
	elif TCalcSelected == TCalcSelect2:
		print("Selected Subtraction")
		print("---------------------------------------------------------------")
		while True:
			Sub1 = int(input("Type in the first number: "))
			Sub2 = int(input("Type in the second number: "))
			SubAnswer = Sub1 - Sub2
			print("")
			SubSelected = int(input("Type in the answer: "))
			print("----------------------------")
			if SubSelected == SubAnswer:
				print(f"The answer is {SubAnswer}! Congratulations! You win")
			else:
				print(f"The answer actually is {SubAnswer}. You Lost. Try again!")
			print("")
			input("Press enter/return to Restart")
			print("---------------------------------------------------------------")
	elif TCalcSelected == TCalcSelect3:
		print("Selected Multiply")
		print("---------------------------------------------------------------")
		while True:
			Mul1 = int(input("Type in the first number: "))
			Mul2 = int(input("Type in the second number: "))
			MulAnswer = Mul1 * Mul2
			print("")
			MulSelected = int(input("Type in the answer: "))
			print("----------------------------")
			if MulSelected == MulAnswer:
				print(f"The answer is {MulAnswer}! Congratulations! You win")
			else:
				print(f"The answer is {MulAnswer}. You Lost. Try again!")
			print("")
			input("Press enter/return to Restart")
			print("---------------------------------------------------------------")
	elif TCalcSelected == TCalcSelect4:
		print("Selected Divide")
		print("---------------------------------------------------------------")
		while True:
			Div1 = float(input("Type in the first number: "))
			Div2 = float(input("Type in the second number: "))
			DivAnswer = Div1 / Div2
			print("")
			DivSelected = float(input("Type in the answer: "))
			print("----------------------------")
			if DivSelected == DivAnswer:
				print(f"The answer is {DivAnswer}! Congratulations! You win")
			else:
				print(f"The answer is {DivAnswer}. You Lost. Try again!")
			print("")
			input("Press enter/return to Restart")
			print("---------------------------------------------------------------")

