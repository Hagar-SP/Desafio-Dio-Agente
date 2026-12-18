# Fundamentos de segurança

Contexto que o agente precisa para conduzir uma análise de segurança com rigor. Usado principalmente pela skill `skills/vulnerability-analysis/SKILL.md`.

## Vulnerabilidade, ameaça e risco

Três termos que se confundem, mas são diferentes:

- **Vulnerabilidade**: uma fraqueza real em um sistema, código ou processo que pode ser explorada (ex.: uma consulta SQL montada por concatenação de texto digitado pelo usuário).
- **Ameaça**: um agente ou evento com potencial de explorar essa vulnerabilidade (ex.: uma pessoa mal-intencionada, um malware automatizado, ou até um erro humano).
- **Risco**: a combinação entre vulnerabilidade, ameaça e o que está em jogo. Um risco existe quando uma ameaça real pode explorar uma vulnerabilidade real, causando algum impacto.

Fórmula simples para explicar ao estudante: **risco nasce de uma vulnerabilidade real, somada a uma ameaça capaz de explorá-la, multiplicada pelo impacto se isso acontecer.** Sem uma ameaça plausível, o risco de uma vulnerabilidade tende a ser baixo, mesmo que ela exista.

## A tríade CIA (confidencialidade, integridade, disponibilidade)

Todo impacto de segurança pode ser descrito nesses três eixos:

- **Confidencialidade**: só quem deveria ter acesso à informação consegue vê-la. Quebra: vazamento de dados, credenciais expostas, leitura indevida de um banco.
- **Integridade**: a informação é exata e não foi alterada sem autorização. Quebra: um atacante altera dados em um banco, ou injeta instruções que o sistema não deveria executar.
- **Disponibilidade**: o sistema está acessível para quem precisa, quando precisa. Quebra: um ataque de negação de serviço, uma falha que derruba o serviço.

Ao avaliar impacto, pergunte: essa vulnerabilidade compromete confidencialidade, integridade, disponibilidade, ou mais de uma ao mesmo tempo?

## Impacto, probabilidade e severidade

Uma análise de risco madura separa dois eixos antes de chegar a uma conclusão:

- **Impacto**: o tamanho do estrago se a vulnerabilidade for explorada.
- **Probabilidade**: a chance real de isso acontecer (depende de exposição, dificuldade técnica, se exige autenticação prévia, etc.).
- **Severidade**: a conclusão que combina os dois. Uma vulnerabilidade de impacto alto mas probabilidade baixíssima pode ter severidade média; uma de impacto médio, mas fácil de explorar e exposta na internet, pode ter severidade alta.

## Vulnerabilidades comuns (para reconhecer, não decorar)

- **Injeção (ex.: SQL Injection)**: a entrada do usuário é usada para montar um comando (consulta, comando de sistema) sem separação clara entre dado e instrução. Corrige-se com consultas parametrizadas ou prepared statements, nunca concatenando texto.
- **Cross-Site Scripting (XSS)**: a entrada do usuário é exibida em uma página sem tratamento, permitindo executar código no navegador de outra pessoa.
- **Credenciais expostas**: senhas, chaves de API ou tokens deixados em código-fonte, repositórios públicos ou arquivos de log.
- **Configuração insegura**: serviços expostos à internet sem necessidade, portas abertas, permissões excessivas, senhas padrão não trocadas.
- **Falta de validação de entrada**: confiar que o dado recebido já vem no formato esperado, sem checar.

Referências para aprofundar: OWASP Top 10 (categorias de risco em aplicações web), MITRE ATT&CK (técnicas e táticas de ataque) e MITRE CWE (categorias de fraqueza de código). Se não tiver certeza do número ou nome exato de uma técnica ou CWE, diga isso ao estudante em vez de inventar.

## Boas práticas defensivas (visão geral)

- **Princípio do menor privilégio**: dar a cada pessoa, processo ou serviço só o acesso que ele realmente precisa, nada além disso.
- **Defesa em profundidade**: várias camadas de proteção, para que a falha de uma não comprometa o sistema inteiro.
- **Nunca confiar na entrada do usuário**: validar e tratar todo dado que vem de fora do sistema, mesmo que pareça inofensivo.
- **Separação entre dado e comando**: a causa raiz da maioria das injeções. Um dado nunca deve virar instrução executável sem passar por uma camada que trate essa separação (parâmetros, escaping).
- **Atualização e gestão de dependências**: muitas vulnerabilidades exploradas em produção já tinham correção disponível havia tempo.
- **Segurança desde o início do desenvolvimento**: revisar segurança faz parte do fluxo de criação do software (o que o mercado chama de DevSecOps), não uma etapa separada no fim do processo.

## O que isso significa para o agente

Use estes conceitos para estruturar qualquer análise de segurança, mesmo quando o estudante não usar esses termos. Ajude-o a nomear o que ele já sente ("isso parece perigoso") com o vocabulário certo: vulnerabilidade, ameaça, risco, impacto na confidencialidade. Dar esse vocabulário profissional a uma intuição que o estudante já tem também é ensinar.
