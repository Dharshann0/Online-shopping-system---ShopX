import mysql.connector as mc
mycon = mc.connect(
    host = "localhost" ,
    user = "root" ,
    password = "@Mysql0!" ,
    database = "shopx")
mycursor = mycon.cursor()
q = "use Shopx"
mycursor.execute(q)
#========================================================INSERTION==========================================================================

def newproductcategory():
    sno = int(input("Enter the new serial number:\t"))
    newpccode = input("Enter the new product category code:\t")
    pcname = input("Enter a new product category name:\t")
    itemcount = int(input("Enter a new product count:\t"))
    q = "insert into product_category  values ({}  , '{}' , '{}'  , {})".format(sno , newpccode , pcname , itemcount)
    mycursor.execute(q)
    mycon.commit()
    #mycon.close()
    print("product category added successfully")

#===================================================================================================================================

def Newproduct():
    newsno = int(input("Enter the new serial number:\t"))
    newpcode = input("Enter the new product code:\t")
    newpname = input("Enter the new product name:\t")
    newpcategory = input("Enter the  product category name:\t")
    newpprice = int(input("Enter the new product price:\t"))
    newstk_count = int(input("Enter the new product's stock count:\t"))
    q = "insert into products  values ({}  , '{}' , '{}' , '{}' , {} ,{})".format(newsno , newpcode , newpname , newpcategory ,newpprice , newstk_count)
    mycursor.execute(q)
    mycon.commit()
    #mycon.close()
    print("product  added successfully")

#====================================================================================================================================
#=================================================MODIFICATION======================================================================
#====================================================================================================================================

def modifycategoryname():
    name = input("Enter the name of the productcategory to modify")
    newname = input("Enter the new name of the product category to modify")
    q = "update product_category set pc_name = '{}' where pc_name = '{}'  ".format(newname , name)
    mycursor.execute(q)
    mycon.commit()
    mycon.commit()
    print("Product category name updated successfully in referance to product category name")

#====================================================================================================================================

def modifycategorycode():
    code = input("Enter the code of the product category to modify")
    newcode = input("Enter the  new code of the product category to modify")
    q = "update product_category set pc_code = '{}' where pc_code = '{}'  ".format(newcode , code)
    mycursor.execute(q)
    mycon.commit()
    mycursor.commit()
    print("Product category code updated successfully in referance to product category code")

#====================================================================================================================================

def modifyproductname():
    name = input("Enter the name of the product to modify")
    newname = input("Enter the new name of the product")
    q = "update products set pname = '{}' where pname = '{}'  ".format(newname , name)
    mycursor.execute(q)
    mycon.commit()
    mycon.commit()
    print("Product name updated successfully in referance to product name")

#====================================================================================================================================

def modifyproducode():
    code = input("Enter the code of the product to modify")
    newcode = input("Enter the new code of the product ")
    q = "update products set pcode = '{}' where pcode= '{}'  ".format(newcode , code)
    mycursor.execute(q)
    mycon.commit()
    print("Product code updated successfully in referance to product code")
#====================================================================================================================================
def modifyproductcategory():
    category= input("Enter the category of the product to modify")
    newcategory= input("Enter the new category of the product ")
    q = "update products set pcode = '{}' where pcode= '{}'  ".format(newcategory , category)
    mycon.execute(q)
    mycon.commit()
    print("Product category updated successfully in referance to product category")
#===================================================================================================================================
def modifyproductprice():
    price = input("Enter the price of the product to modify")
    newprice = input("Enter the new price of the product ")
    q = "update products set pcode = '{}' where pcode= '{}'  ".format(newprice , price)
    mycon.execute(q)
    mycon.commit()
    print("Product price updated successfully in referance to product price")
#================================================================================================================================
def modifyproductcount():
    count = input("Enter the price of the product to modify")
    newcount = input("Enter the new price of the product ")
    q = "update products set stk_count  = '{}' where stk_count = '{}'  ".format(count ,newcount)
    mycon.execute(q)
    mycon.commit()
    print("Product count updated successfully in referance to product price")
#===================================================================================================================================
#===========================================================DELETION===============================================================
#===================================================================================================================================

def deletebypccode():
    code = input("Enter the code of the product category to be deleted:\t")
    q = "delete from product_category where pc_code = '{}'".format(code)
    mycursor.execute(q)
    mycon.commit()
    return "Product category successfully deleted by code"

#===================================================================================================================================

def deletebypcname():
    name = input("Enter the name of the product category to be deleted:\t")
    q = "delete from product_category where pc_name = '{}'".format(name)
    mycursor.execute(q)
    mycon.commit()
    print("Product category successfully deleted by name")

#===================================================================================================================================

def deletebyprice():
    name = input("Enter the name of the product  to be deleted:\t")
    q = "delete from products where pname = {}".format(price)
    mycursor.execute(q)
    mycon.commit()
    print("Product category successfully deleted by price")

#===================================================================================================================================

def deletebypcode():
    code = input("Enter the code of the product  to be deleted:\t")
    q = "delete from products where pcode = '{}'".format(code)
    mycursor.execute(q)
    mycon.commit()
    print("Product category successfully deleted by code")

#===================================================================================================================================

def deletebypname():
    name = input("Enter the name of the product  to be deleted:\t")
    q = "delete from products where pname = '{}'".format(name)
    mycursor.execute(q)
    mycon.commit()
    print("Product category successfully deleted by name")

#===================================================================================================================================

def deletebypcategory():
    price = input("Enter the category of the product  to be deleted:\t")
    q = "delete from products where pc_name = '{}'".format(category)
    mycursor.execute(q)
    mycon.commit()
    print("Product category successfully deleted by category")
#==================================================================================================================================
#==================================================================================================================================
def Viewproductcategory():
    q =  "select * from product_category"
    mycursor.execute(q)
    r = mycursor.fetchall()
    for qw in r:
        print(qw)
    return "Displaying all product category"
#==================================================================================================================================
def Viewproduct():
    q =  "select * from products"
    mycursor.execute(q)
    r = mycursor.fetchall()
    for qr in r:
        print(qr)
    print("Displaying all product")

#==================================================================================================================================
def checkoldcustomer():
    cname = input("Enter customer name:\t")
    cphone = input("Enter customer phone number:\t")
    oldcustomer = False
    q = "select * from customers where customer_name = '{}'".fomat(cname)
    mycursor.execute(q)
    cn = mycursor.fetchone()
    if cname == cn:
        oldcustomer = True
    else:
        oldcustomer = False       
    print("Customer check completed")
#==================================================================================================================================
trolley = []
def buyproducts():    
    print("Enter how you want to buy the product:")
    print("Press 1 -.> To search the product by name:")
    print("Press 2 -.> To search the product by category:")
    print("Press 3 -.> To exit and proceed billing")
    ch = input("Enter your choice:\t")
    flag = True
    while flag:                                                                   #(ch == "1" or "2"):
        if (ch == "1"):
            global trolley
            pname = input("Enter the product your are looking for:\t")
            q = "select * from products where pname ='{}'".format(pname)
            mycursor.execute(q)
            r = mycursor.fetchone()
            s= [r[2],r[3],r[4]]
            print(s)
            print("Order placed")
            trolley = trolley + (s)
            
            print("press 1 to bill \n press 2 to continue")
            ch= input("ENter your choice here: \t")
            if ch == 1:
                billing()
                break
                flag = False
            else:
                pass
        elif(ch =="2"):
            pcategory = input("Enter the product your are looking for:\t")
            q = "select * from products where pname ='{}'".format(pcategory)
            mycursor.execute(q)
            r = mycursor.fetchall()
            allproduct = len(r)
            print("Enter the serial number from the category" , pcategory)
            serialno = int(input("Enter the serial number:\t"))
            for i in range(allproduct):
                if r[i][0] == serialno:
                    s= [r[2],r[3],r[4]]
                    print(s)
                    trolley = trolley + (s) 
                else:
                    pass
            print("press 1 to bill \n press 2 to continue")
            ch= input("ENter your choice here: \t")
            if ch == 1:
                break
                flag = False
            else:
                pass 
        elif ch == "3":
            print("thank youu.....!!!!!!")
            for s in trolley:
                print(s)
            #break 
    '''else:
        print("Enter the valid choices 1 / 2 /3")
        ch = input("Enter your choice")'''
    for s in trolley:
            print(s)
    #return None
            
        
#================================================================================================================================
def billing():
    print("****************************************Shop X****************************************")
    print("S_no              product_name             qty           amt")
    for q in range(len(trolley)):
        si = 1
        for i in range(len(trolley)):
            for q in range(len(trolley)):
                if trolley[i][0] == trolley[q][0]:
                    si = si + 1
            print(q,"              ",trolley[q][2],"             ", si, "           " , si*q[4])

#===================================================================================================================================
#===========================================================FUNCTION CALLS=========================================================
#===================================================================================================================================

print("                                   SHOP **X**                                                       ")
print("1-.>To continue\n2-.>To exit")
masterchoice = int(input("Enter wheather you want to continue or not"))
while (masterchoice == 1 or 2):
    if(masterchoice == 1):
        ch = int(input("Enter your choice:\n1 for Admin\n2 for customer\n3 for choice to leave\t"))
        if (ch ==1):
            print("Welcome!!!\nYou entered as ADMIN\nEnter your credentails\n")
            username = input("Enter your username:")
            username = username.lower() 
            usernamepool = ["dharshan"  , "user" , "u"]
            if username in usernamepool:
                password = input("Enter your password:")
                password = password.lower()
                pswdpool = ["dharshan31" ,"user31" , "u31"]
                if password in pswdpool:
                    print("Welcome!!" , username)
                    print("what operation would you like to perform:" ,username )
                    print("Press 1-.> Insertion")
                    print("Press 2-.> deletion")
                    print("Press 3-.> modification")
                    print("Press 4-.> viewing")
                    print("Press 5-.> exiting")
                    ch = input("choice:\t")
                    while(ch == "1" or ch == "2" or ch == "3" or ch == "4" or ch == "5"):
                        if (ch == "1"):
                            print("what operation would you like to perform:" ,username )
                            print("Press 1-.>Insert a new product category")
                            print("Press 2-.>Insert a new product ")
                            print("Press 3-.> To exit")              
                            ch = input("Choice:\t")
                            while(ch == "1" or ch =="2" or ch =="3"):
                                if ch == "1":
                                    newproductcategory()
                                    break
                                elif ch == "2":
                                    Newproduct()
                                    break
                                elif ch == "3":
                                    print("Exitinggg from the inner loop")
                                    break
                            else:
                                print("invalid choice")            
                                ch = input("Choice:\t")
                            break
                        elif (ch == "2"):
                            print("what operation would you like to perform:" ,username )
                            print("Press 1-.>Delete a product category")
                            print("Press 2-.>Delete a product ")
                            print("Press 3-.> To exit")
                            ch1 = input("Choice:\t")
                            if  ch1 =="3":
                                print("Exiting")
                            elif (ch1 == "1"):
                                #while(ch1 == "1" ):
                                print("How would you like to delete the product category:" , username )
                                print("Press 1-.>Delete by product category code ")
                                print("Press 2-.>Delete a product category name ")
                                '''print("Press 3-.> To Exit ")'''         
                                ch2 = input("Choice:\t")
                                while(ch2 == "1" or  ch2 == "2" or ch2=="3"):
                                    if (ch2 == "1"):
                                        deletebypccode()
                                        break
                                        break
                                    elif ch2 == "2":
                                        deletebypcname()
                                        break
                                        break                                                                                                
                                    else:
                                        print("Exitinggg  fuck")
                                        break
                            elif ch == "2":
                                print("How would you like to delete the product:" , username )
                                print("Press 1-.>Delete by product  code ")
                                print("Press 2-.>Delete a product name ")
                                print("Press 3-.>Delete a product category ")
                                print("Press 4-.>Delete a product price")
                                print("Press 5-.> To exit")
                                ch1 = input("Choice:\t")
                                while(ch1 == "1" or ch1 =="2" or ch1 =="3" or ch1 =="4" or ch1 =="5"):
                                    if (ch1 == "1"):
                                        deletebypcode()
                                        break
                                        break
                                    elif ch1 == "2":
                                        deletebypname()
                                        break
                                        break
                                    elif ch1 == "3":
                                        deletebycategory()
                                        break
                                        break
                                    elif ch1 == "4":
                                        deletebyprice()
                                        break
                                    elif ch1 == "5":
                                        print("Exitinggg in the deletion")
                                        break
                                     
                        elif (ch == "3"):
                            print("what operation would you like to perform:" ,username )
                            print("Press 1-.> Modify a product category")
                            print("Press 2-.>Modify  a  product ")
                            print("Press 3-.> exit")
                            ch1 = input("Choice:\t")
                            #while(ch1 == "1" or ch1 =="2" or ch1 =="3"):
                            if ch1 == "1":
                                print("what operation would you like to perform:" ,username )
                                print("Press 1-.> modify category name:")
                                print("Press 2-.> modify category code:")
                                ch2 = input("Choice:\t")
                                while(ch2 == "1" or ch2 == "2" or ch2 == "3"):
                                    if ch2 == "1":
                                        modifycategoryname()
                                        break
                                    elif ch2 == "2":
                                        modifycategorycode()
                                        break
                                    elif ch2 == "3":
                                        print("exitingggg as hell")
                                        break
                            elif ch == "2":
                                print("what operation would you like to perform:" ,username )
                                print("Press 1-.> modify product name:")
                                print("Press 2-.> modify product code:")
                                print("Press 3-.> modify product category:")
                                print("Press 4-.> modify product price:")
                                print("Press 5-.> modify product count:")
                                print("Press 6-.> to exit")
                                ch = input("Choice:\t")
                                while(ch2 == "1" or ch2 == "2" or ch2 == "3"):
                                    if ch == "1":
                                        modifyproductname()
                                        break
                                    elif ch == "2":
                                        modifyproductcode()
                                        break
                                    elif ch == "3":
                                        modifyproductcategory()
                                        break
                                    elif ch == "4":
                                        modifyproductprice()
                                        break
                                    elif ch == "5":
                                        modifyproductcount()
                                        break
                                    elif ch == "6":
                                        print("exitingggg")
                                        break
                                    else:
                                        print("Invalid choice")
                                        break
                            elif ch == "3":
                                print("EXITINGGG  as hwlll")
                                break 
                        elif ch == "4":
                            print("what operation would you like to perform:" ,username )
                            print("Press 1-.> view a product category")
                            print("Press 2-.>view  a  product ")
                            print("Press 3-.> To exit")
                            ch = input("Choice:\t")
                            if ch == "1":
                                Viewproductcategory()
                                #break
                            elif ch == "2":
                                Viewproduct()
                                #break
                            elif ch == "3":
                                print("You chose to exit")
                                break
                            else:
                                print("Exitinggg agsf")
                                print("you have entered an invalid choice " , ch)
                                break
                        elif ch == "5":
                            print("Thank you !!!")
                            break
                else:
                    print("Your password is invalid | kindly check them")

            else:
                print("your username is  INVALID ; kindly check them")

        elif ch == 2:
            print("what operation would you like to perform:")
            print("Press 1-.> View product category:")
            print("Press 2-.> View products:")
            print("Press 3-.> place order:")
            print("Press 4-.> show billing:")
            ch = input("Choice:\t")
            if ch == "1":
                Viewproductcategory()
            elif ch == "2":
                Viewproduct()
            elif ch == "3":
                buyproducts()        
            elif ch == "4":
                billing()
        elif ch == 3:
            print("You chose to exit\n")
            break         
        else:
            print("Your chouce is invalid.\nEnter a proper choice")
            ch = input("Choice:\t")
    elif(masterchoice == 2):
        print("You chose to Exit")
        break
    else:
        print("YOU ENTERED AN INVALID CHOICE")
        break


