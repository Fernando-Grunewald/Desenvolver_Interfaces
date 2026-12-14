const inputNome = document.getElementById("nome");
const inputIdade = document.getElementById("idade");
const inputCidade = document.getElementById("cidade");
const inputTelefone = document.getElementById("telefone");
const inputEmail = document.getElementById("email");
const botaoCadastrarInfo = document.getElementById("cadastrar_info");
const areaInformacoes = document.getElementById("informacoes_pessoais");

botaoCadastrarInfo.addEventListener("click", () => {
    const nome = inputNome.value.trim();
    const idade = inputIdade.value.trim() === "" ? NaN : Number(inputIdade.value);
    const cidade = inputCidade.value.trim();
    const telefone = inputTelefone.value.trim();
    const email = inputEmail.value.trim();

    if (!nome || Number.isNaN(idade) || !cidade || !telefone || !email) {
        areaInformacoes.textContent = "Preencha todos os campos antes de cadastrar.";
        return;
    }

    const dadosPessoais = {
        nome,
        idade,
        cidade,
        telefone,
        email,
    };

    let htmlResultado = "";
    htmlResultado += `<p><strong>Nome:</strong> ${dadosPessoais.nome}</p>`;
    htmlResultado += `<p><strong>Idade:</strong> ${dadosPessoais.idade} anos</p>`;
    htmlResultado += `<p><strong>Cidade:</strong> ${dadosPessoais.cidade}</p>`;
    htmlResultado += `<p><strong>Telefone:</strong> ${dadosPessoais.telefone}</p>`;
    htmlResultado += `<p><strong>E-mail:</strong> ${dadosPessoais.email}</p>`;

    areaInformacoes.innerHTML = htmlResultado;
});