# todo_cli.py - To-Do List Application (CLI)
# ==========================================

import json
import os
from datetime import datetime

class TodoApp:
    """Aplicação de To-Do List com persistência em JSON"""
    
    def __init__(self, arquivo_dados='tasks.json'):
        """Inicializa a aplicação"""
        self.arquivo_dados = arquivo_dados
        self.tarefas = self.carregar_tarefas()
    
    def carregar_tarefas(self):
        """Carrega tarefas do arquivo JSON"""
        if os.path.exists(self.arquivo_dados):
            try:
                with open(self.arquivo_dados, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def salvar_tarefas(self):
        """Salva tarefas no arquivo JSON"""
        with open(self.arquivo_dados, 'w', encoding='utf-8') as f:
            json.dump(self.tarefas, f, ensure_ascii=False, indent=2)
        print("✓ Tarefas salvas!")
    
    def adicionar_tarefa(self, descricao):
        """Adiciona uma nova tarefa"""
        tarefa = {
            'id': len(self.tarefas) + 1,
            'descricao': descricao,
            'concluida': False,
            'criada_em': datetime.now().isoformat(),
            'concluida_em': None
        }
        self.tarefas.append(tarefa)
        self.salvar_tarefas()
        print(f"✓ Tarefa adicionada: '{descricao}'")
    
    def listar_tarefas(self, filtro='todos'):
        """Lista tarefas com filtro
        
        Filtros:
        - 'todos': Todas as tarefas
        - 'ativas': Apenas não concluídas
        - 'concluidas': Apenas concluídas
        """
        if not self.tarefas:
            print("📭 Nenhuma tarefa adicionada!")
            return
        
        # Filtrar tarefas
        if filtro == 'ativas':
            tarefas_filtradas = [t for t in self.tarefas if not t['concluida']]
        elif filtro == 'concluidas':
            tarefas_filtradas = [t for t in self.tarefas if t['concluida']]
        else:
            tarefas_filtradas = self.tarefas
        
        if not tarefas_filtradas:
            print(f"📭 Nenhuma tarefa {filtro}!")
            return
        
        # Exibir tarefas
        print("\n" + "="*70)
        print(f"📋 TAREFAS ({filtro.upper()})")
        print("="*70)
        
        for tarefa in tarefas_filtradas:
            status = "✓" if tarefa['concluida'] else "○"
            descricao = tarefa['descricao']
            id_tarefa = tarefa['id']
            print(f"[{id_tarefa}] {status} {descricao}")
        
        print("="*70)
        print(f"Total: {len(tarefas_filtradas)} tarefa(s)\n")
    
    def marcar_concluida(self, id_tarefa):
        """Marca uma tarefa como concluída"""
        for tarefa in self.tarefas:
            if tarefa['id'] == id_tarefa:
                tarefa['concluida'] = True
                tarefa['concluida_em'] = datetime.now().isoformat()
                self.salvar_tarefas()
                print(f"✓ Tarefa '{tarefa['descricao']}' marcada como concluída!")
                return
        print("❌ Tarefa não encontrada!")
    
    def desmarcar_concluida(self, id_tarefa):
        """Desmarca uma tarefa como concluída"""
        for tarefa in self.tarefas:
            if tarefa['id'] == id_tarefa:
                tarefa['concluida'] = False
                tarefa['concluida_em'] = None
                self.salvar_tarefas()
                print(f"○ Tarefa '{tarefa['descricao']}' marcada como ativa!")
                return
        print("❌ Tarefa não encontrada!")
    
    def editar_tarefa(self, id_tarefa, nova_descricao):
        """Edita uma tarefa existente"""
        for tarefa in self.tarefas:
            if tarefa['id'] == id_tarefa:
                descricao_antiga = tarefa['descricao']
                tarefa['descricao'] = nova_descricao
                self.salvar_tarefas()
                print(f"✓ Tarefa editada!")
                print(f"  De: {descricao_antiga}")
                print(f"  Para: {nova_descricao}")
                return
        print("❌ Tarefa não encontrada!")
    
    def deletar_tarefa(self, id_tarefa):
        """Deleta uma tarefa"""
        for i, tarefa in enumerate(self.tarefas):
            if tarefa['id'] == id_tarefa:
                descricao = tarefa['descricao']
                self.tarefas.pop(i)
                self.salvar_tarefas()
                print(f"✓ Tarefa '{descricao}' deletada!")
                return
        print("❌ Tarefa não encontrada!")
    
    def obter_estatisticas(self):
        """Retorna estatísticas das tarefas"""
        total = len(self.tarefas)
        concluidas = len([t for t in self.tarefas if t['concluida']])
        ativas = total - concluidas
        
        return {
            'total': total,
            'concluidas': concluidas,
            'ativas': ativas,
            'percentual': (concluidas / total * 100) if total > 0 else 0
        }
    
    def mostrar_menu_principal(self):
        """Exibe o menu principal"""
        print("\n" + "="*70)
        print("📝 TO-DO LIST APPLICATION")
        print("="*70)
        
        stats = self.obter_estatisticas()
        print(f"\n📊 Estatísticas:")
        print(f"   Total: {stats['total']} | Ativas: {stats['ativas']} | Concluídas: {stats['concluidas']}")
        print(f"   Progresso: {stats['percentual']:.1f}%")
        
        print("\n🔧 MENU:")
        print("  1. ✏️  Adicionar tarefa")
        print("  2. 📋 Listar todas as tarefas")
        print("  3. ✓  Listar tarefas ativas")
        print("  4. ✓  Listar tarefas concluídas")
        print("  5. ✓  Marcar tarefa como concluída")
        print("  6. ○  Desmarcar tarefa")
        print("  7. ✏️  Editar tarefa")
        print("  8. 🗑️  Deletar tarefa")
        print("  9. 🧹 Limpar todas as tarefas concluídas")
        print("  0. 🚪 Sair")
        print("="*70)
    
    def limpar_concluidas(self):
        """Remove todas as tarefas concluídas"""
        quantidade = len([t for t in self.tarefas if t['concluida']])
        self.tarefas = [t for t in self.tarefas if not t['concluida']]
        self.salvar_tarefas()
        print(f"✓ {quantidade} tarefa(s) concluída(s) removida(s)!")
    
    def executar(self):
        """Executa o loop principal da aplicação"""
        while True:
            self.mostrar_menu_principal()
            escolha = input("\nEscolha uma opção (0-9): ").strip()
            
            if escolha == '1':
                # Adicionar tarefa
                descricao = input("\n✏️  Digite a tarefa: ").strip()
                if descricao:
                    self.adicionar_tarefa(descricao)
                else:
                    print("❌ Tarefa não pode estar vazia!")
            
            elif escolha == '2':
                # Listar todas
                self.listar_tarefas('todos')
            
            elif escolha == '3':
                # Listar ativas
                self.listar_tarefas('ativas')
            
            elif escolha == '4':
                # Listar concluídas
                self.listar_tarefas('concluidas')
            
            elif escolha == '5':
                # Marcar como concluída
                self.listar_tarefas('ativas')
                try:
                    id_tarefa = int(input("ID da tarefa a concluir: "))
                    self.marcar_concluida(id_tarefa)
                except ValueError:
                    print("❌ ID inválido!")
            
            elif escolha == '6':
                # Desmarcar
                self.listar_tarefas('concluidas')
                try:
                    id_tarefa = int(input("ID da tarefa a desmarcar: "))
                    self.desmarcar_concluida(id_tarefa)
                except ValueError:
                    print("❌ ID inválido!")
            
            elif escolha == '7':
                # Editar
                self.listar_tarefas('todos')
                try:
                    id_tarefa = int(input("ID da tarefa a editar: "))
                    nova_descricao = input("Nova descrição: ").strip()
                    if nova_descricao:
                        self.editar_tarefa(id_tarefa, nova_descricao)
                    else:
                        print("❌ Descrição não pode estar vazia!")
                except ValueError:
                    print("❌ ID inválido!")
            
            elif escolha == '8':
                # Deletar
                self.listar_tarefas('todos')
                try:
                    id_tarefa = int(input("ID da tarefa a deletar: "))
                    confirmacao = input("Tem certeza? (s/n): ").lower()
                    if confirmacao == 's':
                        self.deletar_tarefa(id_tarefa)
                    else:
                        print("Operação cancelada.")
                except ValueError:
                    print("❌ ID inválido!")
            
            elif escolha == '9':
                # Limpar concluídas
                confirmacao = input("Deseja remover todas as tarefas concluídas? (s/n): ").lower()
                if confirmacao == 's':
                    self.limpar_concluidas()
            
            elif escolha == '0':
                # Sair
                print("\n👋 Até logo!\n")
                break
            
            else:
                print("❌ Opção inválida! Tente novamente.")
            
            input("\n[Pressione ENTER para continuar]")

# Executar
if __name__ == "__main__":
    app = TodoApp()
    app.executar()