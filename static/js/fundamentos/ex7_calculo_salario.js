const inputNome = document.getElementById("nome_funcionario");
const inputSalarioAtual = document.getElementById("salario_atual");
const inputPercentual = document.getElementById("percentual_aumento");
const botaoCalcular = document.getElementById("calcular_salario");
const areaResultado = document.getElementById("resultado_salario");

botaoCalcular.addEventListener("click", () => {
    const nome = inputNome.value.trim();
    const salarioAtual = Number(inputSalarioAtual.value);
    const percentual = Number(inputPercentual.value);

    if (!nome || inputSalarioAtual.value === "" || inputPercentual.value === "" || salarioAtual < 0 || percentual < 0) {
        areaResultado.textContent = "Preencha o nome e valores válidos para salário e percentual.";
        return;
    }

    const valorAumento = salarioAtual * (percentual / 100);
    let novoSalario = salarioAtual + valorAumento;

    const formatarMoeda = (valor) =>
        valor.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });

    areaResultado.innerHTML = `
        <p><strong>Funcionário:</strong> ${nome}</p>
        <p><strong>Valor do aumento (${percentual}%):</strong> ${formatarMoeda(valorAumento)}</p>
        <p><strong>Salário atualizado:</strong> ${formatarMoeda(novoSalario)}</p>
    `;
});