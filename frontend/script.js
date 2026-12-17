// ==========================================
// SENTINELA URL
// INTEGRAÇÃO ENTRE FRONTEND E BACKEND
// ==========================================

// Endereço da nossa API Flask
const API_URL = "http://127.0.0.1:5000";


// ==========================================
// 1. IDENTIFICAR ELEMENTOS DA PÁGINA
// ==========================================

const formulario = document.getElementById("form-analise");

const campoURL = document.getElementById("url");

const resultado = document.getElementById("resultado");

const botaoAnalisar = document.getElementById("botao-analisar");


// ==========================================
// 2. ENVIAR URL PARA CLASSIFICAÇÃO
// ==========================================

formulario.addEventListener("submit", async function(event) {

    event.preventDefault();

    const url = campoURL.value.trim();

    // Limpar resultado anterior
    resultado.replaceChildren();

    resultado.hidden = false;
    resultado.className = "resultado";

    if (!url) {
        mostrarErro("Informe um endereço para análise.");
        return;
    }

    // Desabilitar botão durante a análise
    botaoAnalisar.disabled = true;
    botaoAnalisar.textContent = "Analisando endereço...";

    try {

        // Enviar URL para o backend
        const resposta = await fetch(
            `${API_URL}/prever`,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    url: url
                })
            }
        );

        const dados = await resposta.json();

        // Verificar se a API retornou algum erro
        if (!resposta.ok) {
            throw new Error(
                dados.erro || "Não foi possível analisar o endereço."
            );
        }

        // Interpretar a classificação
        if (dados.classe !== 0 && dados.classe !== 1) {
            throw new Error("A API retornou uma classificação inválida.");
        }

        if (dados.classe === 0) {

            mostrarResultado(
                "phishing",
                "Possível phishing identificado",
                "O modelo identificou características associadas a URLs de phishing."
            );

        } else {

            mostrarResultado(
                "legitima",
                "Não identificado como phishing",
                "O modelo classificou o endereço como legítimo. Isso não garante que o site seja seguro."
            );

        }

    } catch (erro) {

        console.error("Erro na análise:", erro);

        mostrarErro(
            erro.message || "Não foi possível comunicar com o servidor."
        );

    } finally {

        // Liberar botão novamente
        botaoAnalisar.disabled = false;
        botaoAnalisar.textContent = "Analisar endereço";

    }

});


// ==========================================
// 3. EXIBIR RESULTADO
// ==========================================

function mostrarResultado(tipo, titulo, mensagem) {

    resultado.replaceChildren();

    resultado.className = `resultado ${tipo}`;

    const tituloElemento = document.createElement("h3");

    tituloElemento.textContent = titulo;

    const mensagemElemento = document.createElement("p");

    mensagemElemento.textContent = mensagem;

    resultado.appendChild(tituloElemento);

    resultado.appendChild(mensagemElemento);

    resultado.hidden = false;

}


// ==========================================
// 4. EXIBIR ERROS
// ==========================================

function mostrarErro(mensagem) {

    resultado.replaceChildren();

    resultado.className = "resultado erro";

    const tituloElemento = document.createElement("h3");

    tituloElemento.textContent = "Atenção";

    const mensagemElemento = document.createElement("p");

    mensagemElemento.textContent = mensagem;

    resultado.appendChild(tituloElemento);

    resultado.appendChild(mensagemElemento);

    resultado.hidden = false;

}