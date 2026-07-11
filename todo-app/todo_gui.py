# todo_gui.py - To-Do List Application (GUI com Tkinter)
# ========================================================

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import json
import os
from datetime import datetime

class TodoGUI:
    """Aplicação de To-Do List com interface gráfica (Tkinter)"""
    
    def __init__(self, root):
        """Inicializa a interface gráfica"""
        self.root = root
        self.root.title("📝 To-Do List Application")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Arquivo de dados
        self.arquivo_dados = 'tasks_gui.json'
        self.tarefas = self.carregar_tarefas()
        
        # Configurar estilo
        self.configurar_estilo()
        
        # Criar interface
        self.criar_interface()
        
        # Atualizar lista
        self.atualizar_lista()
    
    def configurar_estilo(self):
        """Configura cores e estilos"""
        self.root.configure(bg='#f0f0f0')
        self.style = ttk.Style()
        self.style.theme_use('clam')
    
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
    
    def criar_interface(self):
        """Cria a interface gráfica"""
        # Frame superior - Input
        frame_input = ttk.Frame(self.root)
        frame_input.pack(padx=10, pady=10, fill='x')
        
        # Label
        ttk.Label(frame_input, text="Digite uma nova tarefa:").pack()
        
        # Entry
        self.entry_tarefa = ttk.Entry(frame_input, width=50)
        self.entry_tarefa.pack(pady=5)
        self.entry_tarefa.bind('<Return>', lambda e: self.adicionar_tarefa())
        
        # Frame botões
        frame_botoes = ttk.Frame(frame_input)
        frame_botoes.pack(pady=5)
        
        ttk.Button(frame_botoes, text="➕ Adicionar", command=self.adicionar_tarefa).pack(side='left', padx=5)
        ttk.Button(frame_botoes, text="🧹 Limpar", command=self.limpar_concluidas).pack(side='left', padx=5)
        
        # Frame filtro
        frame_filtro = ttk.Frame(self.root)
        frame_filtro.pack(padx=10, pady=5, fill='x')
        
        ttk.Label(frame_filtro, text="Filtrar:").pack(side='left')
        
        self.filtro_var = tk.StringVar(value='todos')
        ttk.Combobox(frame_filtro, textvariable=self.filtro_var, 
                    values=['todos', 'ativas', 'concluidas'], 
                    state='readonly', width=15).pack(side='left', padx=5)
        ttk.Button(frame_filtro, text="🔍 Filtrar", 
                  command=lambda: self.atualizar_lista()).pack(side='left', padx=5)
        
        # Frame lista
        frame_lista = ttk.Frame(self.root)
        frame_lista.pack(padx=10, pady=10, fill='both', expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_lista)
        scrollbar.pack(side='right', fill='y')
        
        # Treeview (lista)
        self.tree = ttk.Treeview(frame_lista, columns=('Tarefa',), show='tree', 
                               yscrollcommand=scrollbar.set, height=15)
        self.tree.pack(fill='both', expand=True)
        scrollbar.config(command=self.tree.yview)
        
        self.tree.column('#0', width=30, anchor='center')
        self.tree.column('Tarefa', width=400)
        self.tree.heading('#0', text='✓')
        self.tree.heading('Tarefa', text='Descrição')
        
        # Frame ações
        frame_acoes = ttk.Frame(self.root)
        frame_acoes.pack(padx=10, pady=10, fill='x')
        
        ttk.Button(frame_acoes, text="✓ Concluir", 
                  command=self.marcar_concluida).pack(side='left', padx=5)
        ttk.Button(frame_acoes, text="○ Ativar", 
                  command=self.desmarcar_concluida).pack(side='left', padx=5)
        ttk.Button(frame_acoes, text="✏️ Editar", 
                  command=self.editar_tarefa).pack(side='left', padx=5)
        ttk.Button(frame_acoes, text="🗑️ Deletar", 
                  command=self.deletar_tarefa).pack(side='left', padx=5)
        
        # Status bar
        self.status_label = ttk.Label(self.root, text="", relief='sunken')
        self.status_label.pack(fill='x', padx=10, pady=5)
    
    def adicionar_tarefa(self):
        """Adiciona uma nova tarefa"""
        descricao = self.entry_tarefa.get().strip()
        
        if not descricao:
            messagebox.showwarning("Aviso", "Digite uma tarefa!")
            return
        
        tarefa = {
            'id': max([t['id'] for t in self.tarefas], default=0) + 1,
            'descricao': descricao,
            'concluida': False,
            'criada_em': datetime.now().isoformat()
        }
        
        self.tarefas.append(tarefa)
        self.salvar_tarefas()
        self.entry_tarefa.delete(0, 'end')
        self.atualizar_lista()
        messagebox.showinfo("Sucesso", f"Tarefa adicionada: {descricao}")
    
    def obter_tarefa_selecionada(self):
        """Obtém a tarefa selecionada"""
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma tarefa!")
            return None
        
        item_id = selecionado[0]
        
        # Encontrar tarefa pelo item_id
        for i, tarefa in enumerate(self.tarefas):
            if self.tree.item(item_id)['text'] == f"{i}":
                return tarefa
        
        return None
    
    def marcar_concluida(self):
        """Marca tarefa como concluída"""
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma tarefa!")
            return
        
        item_id = selecionado[0]
        tarefa_index = int(self.tree.item(item_id)['text'])
        
        if 0 <= tarefa_index < len(self.tarefas):
            self.tarefas[tarefa_index]['concluida'] = True
            self.salvar_tarefas()
            self.atualizar_lista()
    
    def desmarcar_concluida(self):
        """Desmarca tarefa como concluída"""
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma tarefa!")
            return
        
        item_id = selecionado[0]
        tarefa_index = int(self.tree.item(item_id)['text'])
        
        if 0 <= tarefa_index < len(self.tarefas):
            self.tarefas[tarefa_index]['concluida'] = False
            self.salvar_tarefas()
            self.atualizar_lista()
    
    def editar_tarefa(self):
        """Edita uma tarefa existente"""
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma tarefa!")
            return
        
        item_id = selecionado[0]
        tarefa_index = int(self.tree.item(item_id)['text'])
        
        if 0 <= tarefa_index < len(self.tarefas):
            descricao_atual = self.tarefas[tarefa_index]['descricao']
            nova_descricao = simpledialog.askstring("Editar Tarefa", 
                                                    f"Descrição atual: {descricao_atual}\n\nNova descrição:",
                                                    initialvalue=descricao_atual)
            
            if nova_descricao and nova_descricao.strip():
                self.tarefas[tarefa_index]['descricao'] = nova_descricao.strip()
                self.salvar_tarefas()
                self.atualizar_lista()
    
    def deletar_tarefa(self):
        """Deleta uma tarefa"""
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione uma tarefa!")
            return
        
        if messagebox.askyesno("Confirmar", "Tem certeza que deseja deletar?"):
            item_id = selecionado[0]
            tarefa_index = int(self.tree.item(item_id)['text'])
            
            if 0 <= tarefa_index < len(self.tarefas):
                self.tarefas.pop(tarefa_index)
                self.salvar_tarefas()
                self.atualizar_lista()
    
    def limpar_concluidas(self):
        """Remove todas as tarefas concluídas"""
        if messagebox.askyesno("Confirmar", "Remover todas as tarefas concluídas?"):
            self.tarefas = [t for t in self.tarefas if not t['concluida']]
            self.salvar_tarefas()
            self.atualizar_lista()
    
    def atualizar_lista(self):
        """Atualiza a lista de tarefas na interface"""
        # Limpar árvore
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filtrar tarefas
        filtro = self.filtro_var.get()
        if filtro == 'ativas':
            tarefas_filtradas = [t for t in self.tarefas if not t['concluida']]
        elif filtro == 'concluidas':
            tarefas_filtradas = [t for t in self.tarefas if t['concluida']]
        else:
            tarefas_filtradas = self.tarefas
        
        # Adicionar tarefas à árvore
        for i, tarefa in enumerate(self.tarefas):
            if tarefa in tarefas_filtradas:
                status = "✓" if tarefa['concluida'] else "○"
                self.tree.insert('', 'end', text=f"{i}", values=(tarefa['descricao'],))
        
        # Atualizar status
        total = len(self.tarefas)
        concluidas = len([t for t in self.tarefas if t['concluida']])
        ativas = total - concluidas
        
        status_text = f"Total: {total} | Ativas: {ativas} | Concluídas: {concluidas}"
        self.status_label.config(text=status_text)

# Executar
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoGUI(root)
    root.mainloop()