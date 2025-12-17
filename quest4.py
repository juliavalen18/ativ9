class GerenciadorSessao:
    
    _instancia = None
    
    def __init__(self, filme="Matrix", sala=5):

        if GerenciadorSessao._instancia is not None:
            
            raise Exception("Esta classe é um Singleton! Use o método 'get_instancia()'.")
            
        self.filme = filme
        self.sala = sala
        self.assentos_ocupados = set()
        print(f" GerenciadorSessao para '{self.filme}' na Sala {self.sala} criado.")

    @staticmethod
    def get_instancia(filme="Matrix", sala=5):
        
        if GerenciadorSessao._instancia is None:
            
            GerenciadorSessao._instancia = GerenciadorSessao(filme, sala)
        
        return GerenciadorSessao._instancia

    def ocupar_assento(self, assento):
       
        if assento in self.assentos_ocupados:
            print(f" Erro: Assento {assento} JÁ ESTÁ OCUPADO.")
            return False
        else:
            self.assentos_ocupados.add(assento)
            print(f" Sucesso: Assento {assento} reservado para '{self.filme}'.")
            return True

    def mostrar_status(self):

        print(f"\n--- Status da Sessão ---")
        print(f"Filme: {self.filme} (Sala {self.sala})")
        print(f"Assentos Ocupados: {sorted(list(self.assentos_ocupados))}")
        print(f"Total Ocupados: {len(self.assentos_ocupados)}")
        print(f"------------------------")

print("--- Bilheteria 1 ---")
gerenciador_a = GerenciadorSessao.get_instancia()
gerenciador_a.ocupar_assento("A1")
gerenciador_a.ocupar_assento("B5")
gerenciador_a.mostrar_status()

print("\n--- Venda Online ---")

gerenciador_b = GerenciadorSessao.get_instancia() 
print(f"ID da Instância A: {id(gerenciador_a)}")
print(f"ID da Instância B: {id(gerenciador_b)}")
print(f"São a mesma instância? **{gerenciador_a is gerenciador_b}**")

gerenciador_b.ocupar_assento("A1")

gerenciador_b.ocupar_assento("C8")

print("\n--- Bilheteria 2 (Verificação) ---")
gerenciador_c = GerenciadorSessao.get_instancia()

gerenciador_c.mostrar_status()