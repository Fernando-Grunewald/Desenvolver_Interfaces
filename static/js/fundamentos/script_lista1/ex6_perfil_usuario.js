const inputNomeCompleto = document.getElementById("nome_completo");
const inputIdade = document.getElementById("idade");
const inputCidade = document.getElementById("cidade");
const inputProfissao = document.getElementById("profissao");
const botaoMostrarPerfil = document.getElementById("mostrar_perfil");
const areaPerfil = document.getElementById("perfil");

botaoMostrarPerfil.addEventListener("click", () => {
    const nomeCompleto = inputNomeCompleto.value.trim();
    const idade = inputIdade.value.trim() === "" ? NaN : Number(inputIdade.value);
    const cidade = inputCidade.value.trim();
    const profissao = inputProfissao.value.trim();

    if (!nomeCompleto || Number.isNaN(idade) || !cidade || !profissao) {
        areaPerfil.textContent = "Preencha todos os campos do perfil.";
        return;
    }

    const perfil = {
        nomeCompleto,
        idade,
        cidade,
        profissao,
    };

    let htmlPerfil = "";
    htmlPerfil += `<p><strong>Nome completo:</strong> ${perfil.nomeCompleto} <em>(tipo: ${typeof perfil.nomeCompleto})</em></p>`;
    htmlPerfil += `<p><strong>Idade:</strong> ${perfil.idade} <em>(tipo: ${typeof perfil.idade})</em></p>`;
    htmlPerfil += `<p><strong>Cidade:</strong> ${perfil.cidade} <em>(tipo: ${typeof perfil.cidade})</em></p>`;
    htmlPerfil += `<p><strong>Profissão:</strong> ${perfil.profissao} <em>(tipo: ${typeof perfil.profissao})</em></p>`;
    htmlPerfil += `<p><strong>Objeto perfil:</strong> <em>(tipo: ${typeof perfil})</em></p>`;

    areaPerfil.innerHTML = htmlPerfil;
});