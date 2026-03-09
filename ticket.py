

# username :veepin
# password : Virat123@
# This is a railway management system that allows users to manage train details, reservations, and passenger information.
# It includes functionalities such as creating train tables, adding train details, showing train details,
# reserving tickets, checking PNR status, and canceling tickets.
def   extreme():
    a='\n'
    username=input("PLEASE ENTER YOUR USERNAME: ").lower()
    password=input("PLEASE ENTER YOUR PASSWORD:  ")
    if  (username=="veepin" and password=="virat") :
        print(a,"WELCOME YOU ARE LOG IN",a)
        import mysql.connector as T
        database=T.connect(host="Localhost",user="root",passwd="virat")
        p=database.cursor()
        p.execute('create database if not exists management;')
        p.execute('use management;')
        if database.is_connected():
            print("Database is suscessfully connected")
        else:
            print("Connect again not connected")
        def  all():
            def  main():
                print()
                print("********************************************************")
                print()
                print("        WELCOME TO RAILWAY MANAGEMENT SYSTEM       ")
                print()
                print("  1. Create Train table...")
                print()
                print("  2. Add new Train Details...")
                print()
                print("  3. Show Train Details...")
                print()
                print("  4. Reservation of Ticket...")
                print()
                print("  5. Display PNR Status...")
                print()
                print("  6. Cancellation of Ticket...")
                print()
                print("  7. Quite the program...")
                print()

            main()
            #1
            def create_ttable():
                p.execute('create table if not exists train(tname varchar(20),train_id varchar(8),station varchar(25),uptrack varchar(9),dntrack varchar(9),ticket varchar(12),clas varchar(12))')
                print("Table train is created")
                r=input("WANT TO GO TO MAIN MENU PRESS -1\Y OTHERWISE ANY")
                if  r=="1" or r=="Y":
                    all()
                else:
                    print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE")          
            #2
            def addtraindetails():
                list1=[]
                tname=input("Enter train name:").upper()
                list1.append(tname)
                train_id=input("Enter Train_id:")
                list1.append(train_id)
                station=input("Enter station:")
                list1.append(station)
                uptrack=input("Enter uptrack:")
                list1.append(uptrack)
                dntrack=input("Enter downtrack:")
                list1.append(dntrack)
                ticket=input("Enter type of ticket:")
                list1.append(ticket)
                clas=input("Enter class:")
                list1.append(clas)

                trn=(list1)
                mysql="insert into train(tname,train_id,station,uptrack,dntrack,ticket,clas)values(%s,%s,%s,%s,%s,%s,%s)"
                p.execute(mysql,trn)
                database.commit()
                print("RECORD OF TRAIN INSERTED")
                r=input("WANT TO GO TO MAIN MENU PRESS -1\Y OTHERWISE ANY")
                if  r=="1" or r=="Y":
                    all()
                else:
                    print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE ☠️☠️")

            def passengersdetails():
                p.execute('create table if not exists passengers(train_id varchar(8),pasname varchar(20),age varchar(4),sex varchar(2),station varchar(25),uptrack varchar(9),dntrack varchar(9),ticket varchar(12),clas varchar(12),pnrno varchar(5))')
                list1=[]

                train_id=input("Enter Train_id:")
                list1.append(train_id)
                pasname=input("Enter passenger name:")
                list1.append(pasname)
                age=input("Enter the age:")
                list1.append(age)
            # SEX CAN BE ENTERED AS M , F , O WHERE M-MALE F-FEMALE O-0THERS
                sex=input("Enter the sex as M ,F, O:")
                list1.append(sex)
                station=input("Enter station:")
                list1.append(station)
                uptrack=input("Enter uptrack:")
                list1.append(uptrack)
                dntrack=input("Enter downtrack:")
                list1.append(dntrack)
            # TICKET CAN BE OF TATKAL,WAITING,CONFIRM,RAC AND CANCELLED
                tic=input("Enter type of ticket:")
                list1.append(tic)
            #CLASS CAN BE OF TIER1,TIER2,TIER3 AND GENERAL
                clas=input("Enter class:")
                list1.append(clas)
            #PNR NO IS ALWAYS UNIQUE AND MUST BE OF 5-CHARACTER COMBINATION
                pnrno=input("Enter pnr(pesron name record no.)")
                list1.append(pnrno)
                pasnger=(list1)
                mysql="insert into passengers(train_id,pasname,age,sex,station,uptrack,dntrack,ticket,clas,pnrno)values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
                p.execute(mysql,pasnger)
                database.commit()
                    #print("RECORD OF PASSENGER INSERTED")

            #3
            def show_traindetail():
                p.execute('select * from management.train')
                print("THE TRAIN DETAIL ARE AS FOLLOW:-")
                a=[("TRAIN_NAME","TRAIN_ID","STATION","UPTRACK","DOWNTRACK","TICKET","CLASS")]
                for  i in a:
                    print(i)
                for  x in p:
                    print(x)
                r=input("WANT TO GO TO MAIN MENU PRESS -1\Y OTHERWISE ANY")
                if  r=="1" or r=="Y":
                    all()
                else:
                    print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE")

    #4
            def ticketreservation():
                print("  GORAKHDHAM EXPRESS FROM GORAKHPUR STATION:-")
                print()
                print("1.TIER1 RS 7000 PER PERSON")
                print("2.TIER2 RS 5500 PER PERSON")
                print("3.TIER3 RS 4000 PER PERSON")
                print("4.SLEEPER RS 2500 PER PERSON")
                print()
                print(" HUMSAFAR FROM GORAKHPUR STATION:-")
                print()
                print("3.TIER3 RS 4000 PER PERSON")
                print()

                print("AWADH EXPRESS FROM GORAKHPUR STATION:-")
                print("5.GENERAL RS 300 PER PERSON")
                print()
                passengersdetails()
                tic=input("CONFIRM YOUR TICKET CLASS ").upper()
                if  tic=="TIER1" or tic=="1":
                    print("YOUR CHOICE IS 'TIER1' TICKET")
                    s=7000
                elif  tic=="TIER2" or tic=="2":
                    print("YOUR CHOICE IS 'TIER2' TICKET")
                    s=5500
                elif  tic=="TIER3" or tic=="3":
                    print("YOUR CHOICE IS 'TIER3' TICKET")
                    s=4000
                elif  tic=="SLEEPER" or tic=="4":
                    print("YOUR CHOICE IS SLEEPER TICKET")
                    s=2500
                elif tic=="GENERAL" or tic=="5":
                    print("YOUR CHOICE IS GENERAL TICKET")
                    s=300
                else:
                    print("INVALID OPERATION")
                    t=input("Want to try again then press 1 otherwise any")
                    if  t=="1":
                        ticketreservation()
                    else:
                        print("Check in again sir")
                print("YOUR TOTAL TICKET PRICE IS= ",s,"\n")
                r=input("WANT TO GO TO MAIN MENU PRESS -1\Y OTHERWISE ANY")
                if  r=="1" or r=="Y":
                    all()
                else:
                    print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE")



        #5
            def pnrno():
                print("PNR status window")
                a=input("Enter Train_id  :  ")
                b=[("PASNAME","TICKET","UPTRACK","DNTRACK","PNRNO")]
                for i in b:
                    print(i)
                p.execute("select pasname,ticket,uptrack,dntrack,pnrno from passengers where train_id=%s",(a,))
                for i  in p:
                    print(i)
                r=input("WANT TO GO TO MAIN MENU PRESS -1\Y OTHERWISE ANY")
                if  r=="1" or r=="Y":
                    all()
                else:
                    print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE")

        #6            
            def  cancel():
                r=input("PLEASE ENTER YOPUR PNRNO :- ")
                p.execute("update passengers set ticket='cancelled' where pnrno=%s",(r,))
                #database.commit()
                p.execute('select * from passengers')
                for x in p:
                    print(x)
                r=input("WANT TO GO TO MAIN MENU PRESS -1\Y OTHERWISE ANY")
                if  r=="1" or r=="Y":
                    all()
                else:
                    print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE")

        #7            
            def  quite():
                q=input("DO YOU WANT TO QUITE THIS PROGRAM PRESS Y/1 FOR YES OTHERWISE ANY")
                if  q=="Y" or q=="1":
                    print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE")
                else:
                    r=input("WANT TO GO TO MAIN MENU PRESS -1\Y OTHERWISE ANY")
                    if  r=="1" or r=="Y" or r=="y":
                        all()
                    else:
                        print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE☠️")





            a=int(input("ENTER YOUR CHOICE OF OPERATION"))
            if  a==1:
                create_ttable()
            elif  a==2:
                addtraindetails()
            elif a==3:
                show_traindetail()

            elif a==4:
                ticketreservation()
            elif a==5:
                pnrno()
            elif a==6:
                cancel()
            elif  a==7:
                quite()


        all()

    else:
        print(a,"LOGIN FAIL PLEASE ENTER CORRECT USERNAME AND PASSWORD",a)
        a=input("WANT TO TRY AGAIN PRESS-1\Y ELSE ANY : ").upper()
        if  a=="1" or a=="Y":
            extreme()
        else:
            print()
            print("THANK YOU FOR USING THE PROGRAM YOU ARE QUITE")
extreme()


