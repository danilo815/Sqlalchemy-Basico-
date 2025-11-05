from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy import Column, String, Integer
import os 

engine = create_engine("sqlite:///database.db")

Session = sessionmaker(engine)

Base = declarative_base()

class Usuario(Base):
    __tablename__ = 'usuarios'
    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    tipo = Column(String, nullable=False)

def insert_usuario(nome_usuario, tipo_usuario):
    session = Session()
    try:
        if all([nome_usuario, tipo_usuario]):
            usuario = Usuario(nome=nome_usuario, tipo=tipo_usuario)
            session.add(usuario)
            session.commit()
            print(f'Usuário {nome_usuario} cadastrar com Sucesso!')
        else:
            print('É obrigatorio preencher o nome e o tipo do usuários!')
    except Exception as e:
        session.rollback()
        print(f'Ocorreu um erro ao tentar cadastrar o usuário {nome_usuario}: {e}')
    finally:
        session.close()
    
def select_usuario(nome_usuario=''):
    session = Session()
    try:
        if nome_usuario:
            dados = session.query(Usuario).filter(Usuario.nome == nome_usuario)
        else:
            dados = session.query(Usuario).all()

        for i in dados:
            print(f'Usuário: {i.nome} - Tipo {i.tipo}')

    except Exception as e:
        print('Ocorreu algum erro ao consultar o(s) usuários(s)!')
    finally:
        session.close()

def update_nome_usuario(id_usuario, nome_usuario):
    session = Session()
    try:
        if all([id_usuario, nome_usuario]):
            usuario = session.query(Usuario).filter(Usuario.id == id_usuario).first()
            usuario.nome = nome_usuario
            session.commit()
            print('Nome do Usuário atulizado com sucesso!')
        else:
            print('É obrigatorio informar o id e o novo nome do usuário!')
    except:
        session.rollback()
        print('Ocorreu um erro ao atualizar o usuário')
    finally:
        session.close

def delete_usuario(id_usuario):
    session = Session()
    try:
        if id_usuario:
            usuario = session.query(Usuario).filter(Usuario.id == id_usuario).first()
            session.delete(usuario)
            session.commit()
            print(f'Usuário de id {id_usuario} deletado com sucesso!')
        else:
            print('É obrigatório informar o id do Usuário a ser Deletado!')
    except Exception as e:
        session.rollback()
        print(f'Erro ao tentar deletar o Usuario de id: {id_usuario}!')
    finally:
        session.close()

if __name__ == '__main__':
    os.system('cls')
    Base.metadata.create_all(engine)
    #insert_usuario('Vinicius', 'Admin')
    #select_usuario('Vinicius')
    #update_nome_usuario(1, 'Danilo')
    #delete_usuario(2)