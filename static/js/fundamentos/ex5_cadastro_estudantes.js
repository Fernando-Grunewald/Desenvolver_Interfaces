const inputNome = document.getElementById("nome_estudante");
const inputIdade = document.getElementById("idade");
const selectCurso = document.getElementById("curso");
const inputInstituicao = document.getElementById("instituicao");
const botaoCadastrar = document.getElementById("cadastrar");
const areaEstudante = document.getElementById("estudante");

botaoCadastrar.addEventListener("click", () => {
    const nome = inputNome.value.trim();
    const idade = Number(inputIdade.value);
    const cursoCodigo = selectCurso.value;
    const cursoNome = selectCurso.selectedIndex > 0
        ? selectCurso.options[selectCurso.selectedIndex].text
        : "";
    const instituicao = inputInstituicao.value.trim();

    if (!nome || !idade || !cursoCodigo || !instituicao) {
        areaEstudante.textContent = "Preencha todos os campos do estudante.";
        return;
    }

    let resumo = "";
    const estudante = {
        nome,
        idade,
        curso: cursoNome,
        cursoCodigo,
        instituicao,
    };

    resumo = `
        <p><strong>Nome:</strong> ${estudante.nome}</p>
        <p><strong>Idade:</strong> ${estudante.idade} anos</p>
        <p><strong>Curso:</strong> ${estudante.curso}</p>
        <p><strong>Instituição de ensino:</strong> ${estudante.instituicao}</p>
    `;

    areaEstudante.innerHTML = resumo;
});