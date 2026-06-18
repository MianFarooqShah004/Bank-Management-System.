# Bank Management System :

Heading= "  BANK MANAGEMENT SYSTEM   :"
print(Heading)



# Welcome Note To The Users :

Welcome = " Welcome To The Bank OF Syed Farooq Kakakhail & Co Dep/Transact Services Provider"

Paragraph = " We Honouly Welcome To The Users OF Our Services Whom From Every One And Everu Where Counter Artits And Any Public Paragraph Phrase Owner, \n As Our Services Is Easily Provided to You With Exact Claims And Contions Terms OF Priority Facilities To The Public JazakAllah  "

print( Welcome)
print(Paragraph)


# CEO Message :

CEO_MESSAGE = """ I Syed Farooq Kakakhail CEO OF That Services  Honoured To Be As Part OF Revolution In Changing The World Dynamics By Service To The Public By Transpirancy , Accountability  To The Nations Esteemeed Rrequired Comfort.\n \nIt Is My Great Pleasure To Welcome You To Our Institution. Our Vision Is To Build A Trusted Financial Environment Where Every Customer Experiences Reliability, Transparency, And Excellent Service.

At The Bank Of Syed Farooq Kakakhail And Co Dep Transact Services Provider, We Believe That Banking Is More Than Transactions. It Is About Creating Opportunities, Supporting Ambitions, And Building Long Term Relationships With our Clients And Communities.

Our Commitment Is To Provide Dependable Deposit And Transaction Services While Maintaining He Highest Standards Of Professionalism And Innovation. We Aim To Continuously Improve And Adapt To Meet The Changing Needs Of Our Customers.

Thank You For Placing Your Trust In Us. We Look Forward To Serving You And Growing Together Toward A Stronger And More Successful Future.


Syed Farooq Kakakhail

Chief Executive Officer. """


print(CEO_MESSAGE)

print("\n")

print("\n")


Apply_Link= " Below Are The Link OF Apply For Creating An Account In Our Services And Always Visit To Site"
print(Apply_Link)

print("\n")


Link= "apply\\.sfkkdtsp.com.pk"
print(Link)



print("\n")



print("\n")


Site_Permission_Account_Generating_Permission= "Log In(IF Account Already Available) --- In Case Create An In Account"

print(Site_Permission_Account_Generating_Permission)

print("\n")


Welcome_For_Log_In_OR_For_New_One= "Welcome I Bless You Are Okay Inshallah.\nPlease Provide An Acurate Info OF As An User And Remeber Your Lock Password In Case Forgot You Have An Private Option OF Forgot Password ,\n Jazak Allah" 
print(Welcome_For_Log_In_OR_For_New_One)

print("\n")

Log_In= str(input("Click The Log In Button To Get The Log In InterFace, Jazak Allah :"))
print(Log_In)

Log_In_Welcome= "Welcome"

print("\n")



User_Name=str(input("Enter The User Id To Log In(Must Be A Recommende Email Accout That Active Conditions: ) :"))
print(User_Name)

print("\n")

Create_A_Password_Message_OR_Enter_Your_Password= "Create A Pasowrd To Be Private And Strong Very Very Strong :(Must OF 8 Characters)"
print(Create_A_Password_Message_OR_Enter_Your_Password)

print("\n")


Create_Password= str(input("Password :"))
Strong_Password= str(input("Password :"))

if(len(Create_Password and Strong_Password) == 8):
    print("Strong Password")
elif(len(Create_Password or Strong_Password) >=8):
    print("Good") 
else:
    print("Week Password")




Creation_OF_An_Account= str(input("Enter The Appeal For Account Creation :"))
print(Creation_OF_An_Account)

Appeal_Confirming_Age= int(input("Age From Appealing Candidate :"))
Appeal_Confirming_Country= str(input("Citizen Ship Requirement Fullfiling :"))
Appeal_Confirming_Cnic= str(input("Candidate Cnic Validation :"))
Appeal_Confirming_Income= str(input("Enter The Souce OF Income :"))
Appeal_Confirming_Guardian_Consultation_IF_Under_Age= bool(input("Verified Through True An False :"))
Appeal_Confirming_Payment_For_Account_Creation= float(input("Mention The Price You Paid For Account Creation :"))

if(Appeal_Confirming_Age >=18):
    print("Allowed To Generate An Account Be A Part OF Community As Service Gainer .")
elif(Appeal_Confirming_Age <=18):
    print("Please Be Apply For New Generation Account, JazakAllah.")
elif(Appeal_Confirming_Age <=14):
    print("Sorry You Are Not Allowed To Be Part OF That.")
elif(Appeal_Confirming_Age >=70):
    print("For Us A Honour To Serve You We Have Excited To Learn From You , And hope That Our Services Admire You, Inshallah.")
else:
    print("JazaKAllah To You All")


if(Appeal_Confirming_Country == "Pakistan"):
    print("Sure Apply Here Move Forward In Progress, JazakAllah .")
elif(Appeal_Confirming_Country != "Pakistan"):
    print("Sorry Don't By Not Moving Your progress As Your Not Citizen of Pakistan , We Have An Exciting Platform For You As Well, Honuored To Serve You .")
else:
    print("Sure That Matter Most.")



if(len(Appeal_Confirming_Cnic) == 13):
    print("Valid")
else:
    print("Wrong") 



if(Appeal_Confirming_Guardian_Consultation_IF_Under_Age ==True):
    print("Thanks For Confirmation For His/Her Account .")
else:
    print("Sorry Bring Permission(This Have To The Applyer Not To The Guardians, We Respect The Guardian, JazakAllah  )")



if(Appeal_Confirming_Payment_For_Account_Creation == 1000.99):
    print("Jazak Allah For Payment To Proceed .")
else:
    print("Please Pay First , JazakAllah .")


print("\n")
print("\n")
print("\n")
print("\n")


print(Appeal_Confirming_Age)
print(Appeal_Confirming_Country)
print(Appeal_Confirming_Cnic)
print(Appeal_Confirming_Income)
print(Appeal_Confirming_Guardian_Consultation_IF_Under_Age)
print(Appeal_Confirming_Payment_For_Account_Creation)





# ----- Customers Data -----

Customers_Data_Heading= "Customers Data :"

print(Customers_Data_Heading)

Customer_Data={}

print("\n")

Customer1=["Name : Khizer Sajjad .", "Account Number : PK299SFKKDTSP000234","CNIC : 1730147860349"]
print("\n")
Customer2=["Name : Zain Khan .", "Account Number : PK299SFKKDTSP000661","CNIC : 1730147860349"]
print("\n")
Customer3=["Name : Maaz Khan .", "Account Number : PK299SFKKDTSP000246","CNIC : 1730147860349"]
print("\n")
Customer4=["Name : Usman Khan .", "Account Number : PK299SFKKDTSP000876","CNIC : 1730147860349"]
print("\n")
Customer5=["Name : Akmal Khan .", "Account Number : PK299SFKKDTSP000444","CNIC : 1730147860349"]

Customer1.append(("Address : H # 1022", "Street  # 12,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan " ,"."))
print("\n")
Customer2.append(("Address : H # 1011", "Street  # 13,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan " ,"."))
print("\n")
Customer3.append(("Address : H # 1013", "Street  # 14,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan " ,"."))
print("\n")
Customer4.append(("Address : H # 1001", "Street  # 15,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan " ,"."))
print("\n")
Customer5.append(("Address : H # 1002", "Street  # 16,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan ", "."))

Customer_Data["Customer 1"]= Customer1
Customer_Data["Customer 2"]= Customer2
Customer_Data["Customer 3"]= Customer3
Customer_Data["Customer 4"]= Customer4
Customer_Data["Customer 5"]= Customer5

print(Customer_Data)



print("\n")


# ------ Customer Unique Identity Account Number As Well Used For Transaction Processes.

Customer_Unique_ID = "Customer'S Unique ID'S :"
print(Customer_Unique_ID)


print("\n")

Set_OF_Unique_ID =set()


Set_OF_Unique_ID.add(("Address : H # 1022", "Street  # 12,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan " ,"."))

Set_OF_Unique_ID.add(("Address : H # 1011", "Street  # 13,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan " ,"."))

Set_OF_Unique_ID.add(("Address : H # 1013", "Street  # 14,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan " ,"."))

Set_OF_Unique_ID.add(("Address : H # 1001", "Street  # 15,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan " ,"."))

Set_OF_Unique_ID.add(("Address : H # 1002", "Street  # 16,", "Phase # 01", "Hayatabd , Peshawar", "Pakhtun Khwa"," Pakistan ", "."))

print(Set_OF_Unique_ID)





#----- Balance Checking ----

Checking= "Balance Checking"

print(Checking)

print("\n")

On_Front_OF_ATM_Machine= str(input("Answer Mr/Mrs :"))
print(On_Front_OF_ATM_Machine)

print("\n")

Card= str(input("Patch Card In Machine Jazak Allah :"))
print(Card)

print("\n")

Card_Pin= int(input("Enter Your Card 4 Digit Pin :"))
print(Card_Pin)

print("\n")

After_Card= str(input("Wants To Check What Select Please Jazak Allah :"))
print(After_Card)

If1= int(input("Wants To Check Balance :"))
If2= int(input("Wants To Debited Cash From Your Account Select The Amount :"))
If3= float(input("Amount That You Recieved Write Here :"))
If4= bool(input("Are YOu Satisfy :"))

print(If1)
print(If2)
print(If3)
print(If4)




if(Card_Pin== 2004 and If1):
    print(input("You Have That Amount Jazak Allah :"))
elif(Card_Pin== 2004 and If2):
    print(int(input("Enter The Amount You Will Get IT Inshallah Safely JazakAllah: ")))
elif(Card_Pin== 2004 and If3):
    print(input("Are You Recieved The Amount (Please Click The Confirmed Tag :) : "))      
elif(Card_Pin== 2004 or If4== False):
    print(input("Very Sad ."))      



# Process OF Transaction Continuously 


while True :
    print(" 1) Balance Checked")
    print(" 2) Deposited")
    print(" 3) With Drawl")
    print(" 4) Exit")

    Option= int(input("Choose One OF the Above :"))


    if(Option == 1):
        print("Balance : 5000")
    elif(Option == 2):
        print("Deposited")
    elif(Option == 3):
        print("With Draw Done")
    elif(Option == 4):
        break      


print("\n")
print("\n")
print("\n")
print("\n")
print("\n")
print("\n")

print("Jazak Allah For Visiting , As Well For Taking Our Services.")

print("From :\n" \
"Syed Farooq Kakakhail.\n6/17/2026")