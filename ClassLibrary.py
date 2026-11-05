class GlobalFunction():
    def Subfields():
        Subfields=["Machine Learning",
                    "Neural Networks",
                    "Vision",
                    "Robotics",
                    "Speech Processing",
                    "Natural Language Processing"]
        print("Sub-fields in AI are:")
        for Fields in Subfields:
            print(Fields)

    def CheckOddorEven():
        Number=int(input("Enter the Number"))
        if(Number%2==0):
            print(Number,"Even Number")
        else:
            print(Number,"Odd Number")

    def MarriageEligible():
        Genter=input("Your Gender:")
        Age=int(input("Your Age:"))
        if(Genter=="Male"):
            if(Age>=20):
                print("Eligible for Marriage")
            else:
                 print("Not Eligible for Marriage")
        elif(Genter=="Female"):
            if(Age>=18):
              print("Eligible for Marriage")
            else:
              print("Not Eligible for Marriage")

    def Percentage():
        subject1=int(input("subject1:"))
        subject2=int(input("subject2:"))
        subject3=int(input("subject3:"))
        subject4=int(input("subject4:"))
        subject5=int(input("subject5:"))
        Total=subject1+subject2+subject3+subject4+subject5
        print("Total:",Total)
        print("Percentage:",Total/5)
       
            

    def Perimterandtriangle():
            Height=int(input("Height:"))
            Breadth=int(input("Breadth:"))
            Arearofformula=(Height*Breadth)/2
            print("Area of formula",Arearofformula)
            Height1=int(input("Height1:"))
            Height2=int(input("Height2:"))
            Breadth=int(input("Breadth:"))
            Perimeterformula=Height1+Height2+Breadth
            print("Perimeter of Triangle:",Perimeterformula)