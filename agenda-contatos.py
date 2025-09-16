contatos = [
      {
            'nome': 'Maria',
            'telefone': '123456789',
            'email': 'maria@example.com',
            'favorito': True
      }
]

def noContact(contatos):
      if not contatos:
            print(f"Nenhum contato cadastrado.")
            return True
      return False

def toggleFavorite(contatos):
      print("\n--- Marcar/Desmarcar Favorito ---")
      if noContact(contatos):
            return
      showContact(contatos)
      indice = selectIndex(contatos)
      contato = contatos[indice]
      contato['favorito'] = not contato.get('favorito', False)
      status = 'marcado como favorito' if contato['favorito'] else 'removido dos favoritos'
      print(f"Contato '{contato['nome']}' {status}!\n")

def selectIndex(contatos):
      while True:
            try:
                  indice = int(input(f"Digite o número do contato: ")) - 1
                  if indice < 0 or indice >= len(contatos):
                        print("Contato inválido.")
                        continue
                  return indice
            except ValueError:
                  print("Valor inválido. Tente novamente.")

def showContact(contatos):
      print("\n--- Contatos cadastrados ---")
      if noContact(contatos):
            return
      for indice, contato in enumerate(contatos):
            favorito = '⭐' if contato.get('favorito') else ' '
            print(f"{indice + 1} - Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']} {favorito}")

def saveContact(contatos):
      print("\n--- Novo Contato ---")
      nome = input("Nome: ")
      telefone = input("Telefone: ")
      email = input("Email: ")
      contato = {
            'nome': nome,
            'telefone': telefone,
            'email': email,
            'favorito': False
      }
      contatos.append(contato)
      print("Contato salvo com sucesso!\n")


def editContact(contatos):
      print("\n--- Editar Contato ---")
      if noContact(contatos):
            return
      showContact(contatos)
      indice = selectIndex(contatos)
      contato = contatos[indice]
      novo_nome = input(f"Novo nome [{contato['nome']}]: ") or contato['nome']
      novo_telefone = input(f"Novo telefone [{contato['telefone']}]: ") or contato['telefone']
      novo_email = input(f"Novo email [{contato['email']}]: ") or contato['email']
      contato['nome'] = novo_nome
      contato['telefone'] = novo_telefone
      contato['email'] = novo_email
      print("\nContato atualizado com sucesso!\n")


def deleteContact(contatos):
      print("\n--- Deletar Contato ---")
      if noContact(contatos):
            return
      showContact(contatos)
      indice = selectIndex(contatos)
      contato = contatos.pop(indice)
      print(f"Contato '{contato['nome']}' deletado com sucesso!\n")


while True:
      print(f"""\n#### Agenda ####
\nEscolha uma das opções abaixo:
1 - Mostrar contatos
2 - Salvar contato
3 - Editar contato
4 - Deletar contato
5 - Marcar/desmarcar contato como favorito
6 - Sair""")

      itemSelected = int(input("\nDigite o número da opção desejada: "))

      if itemSelected == 1:
            showContact(contatos)

      if itemSelected == 2:
            saveContact(contatos)

      if itemSelected == 3:
            editContact(contatos)

      if itemSelected == 4:
            deleteContact(contatos)

      if itemSelected == 5:
            toggleFavorite(contatos)

      if itemSelected == 6:
            break

print('Fechando agenda...')


