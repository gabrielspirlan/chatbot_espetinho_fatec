from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet, AllSlotsReset

PRECO_ESPETINHO = {
    "carne": 8.0,
    "frango": 7.0,
    "queijo coalho": 9.0,
    "coração": 8.0,
    "pão de alho": 6.0
}

PRECO_BEBIDA = {
    "refrigerante": 5.0,
    "suco": 10.0,
    "cerveja": 8.0
}

class ActionResumoPedido(Action):
    def name(self) -> Text:
        return "action_resumo_pedido"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        carrinho = tracker.get_slot("carrinho") or []
        raw_entities = tracker.latest_message.get('entities', [])
        
        entities = []
        vistos = set()
        for e in raw_entities:
            chave = f"{e['start']}_{e['end']}_{e['entity']}"
            if chave not in vistos:
                entities.append(e)
                vistos.add(chave)

        ent_quantidades = [e for e in entities if e['entity'] == 'quantidade']
        ent_itens = [e for e in entities if e['entity'] in ['tipo_espetinho', 'bebida']]
        
        novos_itens = []
        mapa_qtd = {
            "um": 1, "uma": 1, "dois": 2, "duas": 2, "tres": 3, "três": 3, 
            "quatro": 4, "cinco": 5, "seis": 6, "sete": 7, "oito": 8, 
            "nove": 9, "dez": 10, "onze": 11, "doze": 12, "treze": 13,
            "quatorze": 14, "quinze": 15, "vinte": 20
        }

        for item in ent_itens:
            tipo_item = "espetinho" if item['entity'] == 'tipo_espetinho' else "bebida"
            nome_item = item['value'].lower()
            
            qtd_encontrada = 1
            for q in ent_quantidades:
                distancia = item['start'] - q['end']
                if 0 <= distancia < 20: 
                    valor_q = q['value'].lower()
                    qtd_encontrada = mapa_qtd.get(valor_q, valor_q)
                    try: qtd_encontrada = int(qtd_encontrada)
                    except: qtd_encontrada = 1
                    break
            
            novos_itens.append({"tipo": tipo_item, "nome": nome_item, "qtd": qtd_encontrada})

        if not novos_itens and not carrinho:
            dispatcher.utter_message(text="Opa! O que você vai querer pedir? Temos diversos espetinhos e bebidas. 🍢")
            return []

        temp_carrinho = {}
        for item in carrinho:
            nome_limpo = item['nome'].rstrip('s')
            chave = f"{item['tipo']}_{nome_limpo}"
            temp_carrinho[chave] = item

        for item in novos_itens:
            nome_limpo = item['nome'].rstrip('s')
            chave = f"{item['tipo']}_{nome_limpo}"
            if chave in temp_carrinho:
                temp_carrinho[chave]['qtd'] += item['qtd']
            else:
                temp_carrinho[chave] = item

        carrinho_atualizado = list(temp_carrinho.values())

        resumo = f"🔥 **CARRINHO ATUAL - ESPETINHO DA FATEC** 🔥\n\n"
        total = 0.0

        for item in carrinho_atualizado:
            nome_base = item['nome'].lower().rstrip('s')
            qtd = item['qtd']
            if item['tipo'] == "espetinho":
                preco = PRECO_ESPETINHO.get(nome_base, 8.0)
                resumo += f"- {qtd}x Espetinho de {nome_base.capitalize()} (R$ {preco*qtd:.2f})\n"
                total += (preco * qtd)
            else:
                preco = PRECO_BEBIDA.get(nome_base, 5.0)
                resumo += f"- {qtd}x {nome_base.capitalize()} (R$ {preco*qtd:.2f})\n"
                total += (preco * qtd)

        resumo += f"\n💰 **Total acumulado: R$ {total:.2f}**\n\n"
        resumo += "Deseja algo mais ou podemos confirmar o pedido?"

        dispatcher.utter_message(text=resumo)
        return [SlotSet("carrinho", carrinho_atualizado)]

class ActionCancelarPedido(Action):
    def name(self) -> Text:
        return "action_cancelar_pedido"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="Sem problemas, limpei o seu carrinho. Pedido cancelado com sucesso! 🗑️")
        return [AllSlotsReset(), SlotSet("carrinho", [])]

class ActionConfirmarPedido(Action):
    def name(self) -> Text:
        return "action_confirmar_pedido"

    def run(self, dispatcher, tracker, domain):
        carrinho = tracker.get_slot("carrinho") or []
        if not carrinho:
            dispatcher.utter_message(text="Seu carrinho está vazio! Peça algo antes de confirmar. 🍢")
            return []

        dispatcher.utter_message(text="🔥 **PEDIDO CONFIRMADO!** 🔥\n\nO churrasqueiro já recebeu seu pedido e está preparando tudo com capricho. Em breve chegará aí na sua sala!\n\nObrigado pela preferência! 🍢🚀")
        
        # Limpa o carrinho após confirmar
        return [AllSlotsReset(), SlotSet("carrinho", [])]