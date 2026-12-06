from db import DB

class ContactBook:

    def __init__(self,user):
        self.__user = user


    def contact_create(self):
        print("Add Details of Contact")

        try:
            name = str(input("Enter Name")).strip()
            if len(name)<1:
                return print("Name is not valid")
            phone = input("Enter Phone no.").strip()
            if len(phone) != 10 or not phone.isdigit():
                return print("Phone Number is Invalid")
            status = DB.exist_or_not(self.__user,phone)
            if status:
                dic = {"name":name,"phone":phone}
                DB.insert(self.__user,dic)
                print("Contact added")
            else:
                return print("contact already exist")

            
        except Exception as e:
            print("Error Occured")
            print(e)




    def contact_update(self):
        print("Update Details of Contact")

        contacts = DB.get_data()
        for contact in contacts[self.__user]:
            print(contact)
        
        try:
            choice = input("Enter contact name you want to edit: ").strip()
            for contact in contacts[self.__user]:
                if contact["name"].lower() == choice.lower():

                    name = str(input("Enter New Name: ")).strip()
                    if len(name)<1:
                        return print("Name is not valid")
                    phone = input("Enter New Phone no.: ").strip()

                    if len(phone) != 10 or not phone.isdigit():
                        return print("Phone Number is Invalid")
                    status = DB.exist_or_not(self.__user,phone)
                    if status:
                        contact["name"] = name
                        contact["phone"] = phone
                        DB.update(self.__user,contacts[self.__user])
                        print("Contact Updated Successfully")
                        break

                    else:
                        return print("phone no already exist ")
                    
                else:
                    return print("Not in contact list")

        except Exception as e:
            print("Error Occurred")
            print(e)



    def contact_read(self):
        print("All Contacts")
        
        contacts = DB.read(self.__user)

        for user in contacts:
            for name,value in user.items():
                print(f"{name} : {value}")


    def contact_del(self):
        print("Delete Contact")
        
        contacts = DB.get_data()
        for contact in contacts[self.__user]:
                print(contact)    
        try:
            choice = input("Enter contact name you want to delete: ").strip()
            for contact in contacts[self.__user]:
                if contact["name"].lower() == choice.lower():
                    DB.delete(self.__user,contact)
                    print("Contact Deleted Sucessfully")
                    break

                else:
                    return print("No Contact to delete by this name")

        except Exception as e:
                print("Error Occurred")
                print(e)


        
s1 = ContactBook("Rudraksh")
s1.contact_read()
s1.contact_create()
# s1.contact_read()
# s1.contact_del()
# s1.contact_read()


        





 


