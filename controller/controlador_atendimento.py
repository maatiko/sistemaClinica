from exception.cpf_nao_encontrado import CpfNaoEncontradoException
from exception.registro_nao_encontrado import RegistroNaoEncontradoException
from datetime import date, datetime
from model.atendimento import Atendimento
from model.procedimento import Procedimento
from view.tela_atendimento import TelaAtendimento
from dao.dao_atendimento import AtendimentoDAO
class ControladorAtendimento:
    def __init__(self,controlador_sistema):
        self.__dao_atendimentos = AtendimentoDAO()
        self.__tela= TelaAtendimento(self)
        self.__sistema = controlador_sistema

    def abrir_tela(self):
        self.__tela.menu_consulta()

    def agendar_consulta(
        self,
        nome_clinica,
        cpf_paciente,
        registro_profissional,
        codigo_tipo_atendimento,
        data_str,
        horario_inicio_str,
        horario_fim_str,):
        clinica = self.__sistema.buscar_clinica(nome_clinica)
        if not nome_clinica or not cpf_paciente or not registro_profissional or codigo_tipo_atendimento is None or not data_str or not horario_inicio_str or not horario_fim_str:
            raise ValueError("Todos os campos do agendamento são obrigatórios.")
        
        if not clinica:
            raise ValueError(f"Clínica '{nome_clinica}' não cadastrada.")

        paciente = self.__sistema.buscar_paciente_cpf(cpf_paciente)
        if not paciente:
            raise CpfNaoEncontradoException(cpf_paciente)

        profissional = self.__sistema.buscar_profissional_registro(registro_profissional)
        if not profissional:
            raise RegistroNaoEncontradoException(registro_profissional)

        tipo_atendimento = self.__sistema.buscar_tipo_atendimento_por_codigo(codigo_tipo_atendimento)
        if tipo_atendimento is None:
            raise ValueError(f"Tipo de atendimento com código '{codigo_tipo_atendimento}' não cadastrado.")

        data_conv = self.__converter_data(data_str)
        horario_inicio = self.__converter_horario(horario_inicio_str)
        horario_fim = self.__converter_horario(horario_fim_str)
        self.__validar_intervalo(horario_inicio, horario_fim)
        
        self.__verificar_expediente(clinica, horario_inicio, horario_fim)

        nova_consulta = Atendimento(
            clinica,
            paciente,
            profissional,
            tipo_atendimento,
            data_conv.strftime("%d/%m/%Y"),
            horario_inicio.strftime("%H:%M"),horario_fim.strftime("%H:%M"),self.__pegar_maior_id_atendimento(),)
        self.__verificar_colisao(nova_consulta)

        self.__dao_atendimentos.add(nova_consulta)
        return nova_consulta.id_atendimento
    
    
    def adicionar_procedimento_na_consulta(self, id_atendimento, desc, custo, registro_prof):
        consulta = self.buscar_consulta_por_id(id_atendimento)
        prof = self.__sistema.buscar_profissional_registro(registro_prof)
        if not prof:
            raise RegistroNaoEncontradoException(registro_prof)
            
        proc = Procedimento(
            self.__pegar_maior_codigo_procedimento(consulta) + 1,
            desc,
            custo,
            prof,
        )
        consulta.adicionar_procedimento(proc)
        self.__dao_atendimentos.update(consulta.id_atendimento, consulta)
        return True
    
    def excluir_procedimento_da_consulta(self, id_atendimento, descricao_procedimento):
        consulta = self.buscar_consulta_por_id(id_atendimento)

        procedimento_alvo = None
        for procedimento in consulta.procedimentos:
            if procedimento.descricao.strip().lower() == descricao_procedimento.strip().lower():
                procedimento_alvo = procedimento
                break
                
        if not procedimento_alvo:
            raise ValueError(f"Procedimento '{descricao_procedimento}' não encontrado nesta consulta.")

        consulta.remover_procedimento(procedimento_alvo)
        self.__dao_atendimentos.update(consulta.id_atendimento, consulta)
        return True

    def alterar_procedimento_da_consulta(
        self,
        id_atendimento,
        desc_atual,
        nova_desc,
        novo_custo,
        novo_registro_prof,
    ):
        consulta = self.buscar_consulta_por_id(id_atendimento)

        procedimento_alvo = None
        for procedimento in consulta.procedimentos:
            if procedimento.descricao.strip().lower() == desc_atual.strip().lower():
                procedimento_alvo = procedimento
                break
                
        if not procedimento_alvo:
            raise ValueError(f"Procedimento '{desc_atual}' não encontrado nesta consulta.")

        novo_profissional = procedimento_alvo.profissional
        if novo_registro_prof != procedimento_alvo.profissional.registro:
            novo_profissional = self.__sistema.buscar_profissional_registro(novo_registro_prof)
            if not novo_profissional:
                raise RegistroNaoEncontradoException(novo_registro_prof)

        procedimento_novo = Procedimento(
            procedimento_alvo.codigo,
            nova_desc,
            novo_custo,
            novo_profissional,
        )
        indice = consulta.procedimentos.index(procedimento_alvo)
        consulta.procedimentos[indice] = procedimento_novo
        self.__dao_atendimentos.update(consulta.id_atendimento, consulta)
        return True

    def listar_procedimentos_da_consulta(self, id_atendimento):
        consulta = self.buscar_consulta_por_id(id_atendimento)
        return list(consulta.procedimentos)
    
    def __verificar_colisao(self, nova_consulta, consulta_ignorada=None):
        for consulta in self.__dao_atendimentos.get_all():
            if consulta is consulta_ignorada or consulta.data != nova_consulta.data:
                continue

            inicio_existente = self.__converter_horario(consulta.horario)
            fim_existente = self.__converter_horario(consulta.horario_fim)
            inicio_novo = self.__converter_horario(nova_consulta.horario)
            fim_novo = self.__converter_horario(nova_consulta.horario_fim)
            ha_sobreposicao = inicio_novo < fim_existente and fim_novo > inicio_existente

            if not ha_sobreposicao:
                continue
            if consulta.paciente.cpf == nova_consulta.paciente.cpf:
                raise ValueError("O paciente já possui um atendimento neste intervalo.")
            if consulta.profissional.registro == nova_consulta.profissional.registro:
                raise ValueError("O profissional já possui um atendimento neste intervalo.")
    
    def excluir_consulta(self, id_atendimento):
        consulta = self.buscar_consulta_por_id(id_atendimento)
        self.__dao_atendimentos.remove(consulta.id_atendimento)
        return True

    def listar_consultas(self):
            return list(self.__dao_atendimentos.get_all())

    def listar_tipos_atendimento(self):
        return self.__sistema.listar_tipos_atendimento()

    def alterar_dados_consulta(self,id_atendimento,nova_data,novo_horario_inicio,novo_horario_fim,):
        consulta = self.buscar_consulta_por_id(id_atendimento)
        nova_data_conv = self.__converter_data(nova_data)
        novo_hor_inicio = self.__converter_horario(novo_horario_inicio)
        novo_hor_fim = self.__converter_horario(novo_horario_fim)
        self.__validar_intervalo(novo_hor_inicio, novo_hor_fim)

        nova_consulta = Atendimento(
            consulta.clinica,
            consulta.paciente,
            consulta.profissional,
            consulta.tipo,
            nova_data_conv.strftime("%d/%m/%Y"),
            novo_hor_inicio.strftime("%H:%M"),
            novo_hor_fim.strftime("%H:%M"),
            consulta.id_atendimento,
        )
        self.__verificar_expediente(consulta.clinica, novo_hor_inicio, novo_hor_fim)
        self.__verificar_colisao(nova_consulta, consulta)
        consulta.data = nova_data_conv.strftime("%d/%m/%Y")
        consulta.horario = novo_hor_inicio.strftime("%H:%M")
        consulta.horario_fim = novo_hor_fim.strftime("%H:%M")
        self.__dao_atendimentos.update(consulta.id_atendimento, consulta)
        return True

    def buscar_consulta_por_id(self, id_atendimento):
        try:
            id_validado = int(id_atendimento)
        except (TypeError, ValueError):
            raise ValueError("O ID do atendimento deve ser um número inteiro.")

        if id_validado <= 0 or str(id_atendimento).strip() != str(id_validado):
            raise ValueError("O ID do atendimento deve ser um número inteiro positivo.")

        consulta = self.__dao_atendimentos.get(id_validado)
        if consulta is not None:
            return consulta
                
        raise ValueError(f"Atendimento com ID {id_validado} não encontrado.")
    
    def __converter_data(self, data_consulta):
        if isinstance(data_consulta, str):
            try:
                data_consulta = datetime.strptime(data_consulta, "%d/%m/%Y").date()
            except ValueError:
                raise ValueError("Data inválida. Use o formato DD/MM/AAAA.")
        elif isinstance(data_consulta, datetime):
            data_consulta = data_consulta.date()
        elif not isinstance(data_consulta, date):
            raise ValueError("Data inválida. Use o formato DD/MM/AAAA.")

        if data_consulta < date.today():
            raise ValueError("A data do atendimento não pode ser anterior a hoje.")

        return data_consulta

    def __converter_horario(self, horario_str):
        if not horario_str:
            raise ValueError("Horário não informado.")
        
        try:
            return datetime.strptime(horario_str, "%H:%M").time()
        except ValueError:
            raise ValueError("Formato de horário inválido. Use HH:MM (ex: 14:30).")

    def __validar_intervalo(self, horario_inicio, horario_fim):
        if horario_fim <= horario_inicio:
            raise ValueError("O horário de fim deve ser posterior ao horário de início.")

    def __verificar_expediente(self, clinica, horario_inicio, horario_fim):
        try:
            if isinstance(clinica.horario_abertura, str):
                abertura = datetime.strptime(clinica.horario_abertura, "%H:%M").time()
            else:
                abertura = clinica.horario_abertura

            if isinstance(clinica.horario_fechamento, str):
                fechamento = datetime.strptime(clinica.horario_fechamento, "%H:%M").time()
            else:
                fechamento = clinica.horario_fechamento
        except ValueError:
            raise ValueError("O horário de funcionamento da clínica está em um formato inválido no sistema.")

        if abertura >= fechamento:
            raise ValueError("O horário de funcionamento da clínica está configurado incorretamente.")

        if horario_inicio < abertura or horario_fim > fechamento:
            raise ValueError(
                f"Horário fora do expediente! A {clinica.nome} funciona de "
                f"{abertura.strftime('%H:%M')} às {fechamento.strftime('%H:%M')}."
            )
    
    def __pegar_maior_id_atendimento(self):
        id_atendimento = 0
        for atendimento in self.__dao_atendimentos.get_all():
            if atendimento.id_atendimento > id_atendimento:
                id_atendimento = atendimento.id_atendimento
        return id_atendimento + 1

    def __pegar_maior_codigo_procedimento(self, consulta):
        codigo = 0
        for procedimento in consulta.procedimentos:
            if procedimento.codigo > codigo:
                codigo = procedimento.codigo
        return codigo
