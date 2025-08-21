from entity.usuario import Users
from replit import clear
from menu import Menu
list_users = []

def check_option(option):
    if option.isnumeric():
        if int(option) < 1 or int(option) > 5:
            return True
    elif option.isalpha():
        return True

def check_menu_value():
    check_value = Menu.principal_menu()
    while check_option(check_value):
        print("-------------------------------------------------------")
        print("Valor invalido. Escolha um valor valido")
        print("-------------------------------------------------------")
        check_value = Menu.principal_menu()

    return int(check_value)

def check_dataBase(lista_values):
    return len(lista_values) +1
    
def create_user(list_user):
    print("-------------------------------------------------------")
    nome = input("Digite o nome do usuario: ")
    telefone = input("Digite o telefone do usuario: ")
    email=  input("Digite o e-mail do usuarios: ")
    id = check_dataBase(list_user)

    return Users(nome, telefone, email, id)
    
def save_user(user):
    list_users.append(user)
    clear()

def search_user(id):
    for user in list_users:
        if user.get_id() == id:
             return user

def listing_users():
    if len(list_users) > 0:
        print("-------------------------------------------------------")
        print("TODOS OS USUARIOS CADASTRADOS:")
        for user in list_users:
           print(user.to_String())
        print("-------------------------------------------------------")
    else:
        Menu.user_not_registered()
        print()

def delete_user():
    listing_users()
    id_input = input("Digite o ID do usuario: ")
    if not id_input.isdigit():
        print("ID invalido. Digite um número válido!")
        return
    id = int(id_input)
    if len(list_users) > 0:
        user = search_user(id)
        print("-------------------------------------------------------")
        if user not in list_users or user is None:
                print("ID invalido. Digite um ID valido!")
                return    
        print(user.to_String())
        print(f"User in list: {'Sim' if user in list_users else 'Nao'}")
        list_users.remove(user)
        print("Usuario Removido com sucesso!")
        print("-------------------------------------------------------")
    else:
      Menu.user_not_registered()

def user_update():
    listing_users()
    id = int(input("Digite o ID do usuario que deseja atualizar: "))
    user = search_user(id)
    if user not in list_users or user is None:
        print("ID invalido. Digite um ID valido!")
        return
    
    Menu.menu_update()
    options = int(input("Digite o numero de uma opcao: "))
    while options != 4:
        if options == 1:
           email = input("Digite o e-mail desejado: ").strip(" ")
           user.set_email(email if len(email) != 0 else user.get_email())
           Menu.menu_update()
        elif options == 2:
            phone = input("Digite o telefone desejado: ").strip(" ")
            try:
                int(phone)
                user.set_telefone(phone if len(phone) != 0 else user.get_telefone())
            except:
                print("Digite um telefone valido!")
            Menu.menu_update()
        elif options == 3:
            name = input("Digite o nome desejado: ").strip(" ")
            user.set_nome(name if len(name) != 0 else user.get_nome())
            print()
        else:
            print("Valor invalido!")
            Menu.menu_update()
        options = int(input("Digite o numero de uma opcao: "))
    print("-------------------------------------------------------")
    print("Usuario atualizado com sucesso!")
    print("-------------------------------------------------------")

def main():
   value = check_menu_value()
   while value != 5: 
        if value == 1:
            clear()
            save_user(create_user(list_users))
        elif value == 2:
            clear()
            delete_user()
        elif value == 3:
            clear()
            user_update()
        elif value == 4:
            clear()
            listing_users()
        value = check_menu_value()
    
if __name__ == "__main__":
    clear()
    main()


