const inputNomeProduto = document.getElementById("nome_produto");
const inputPreco = document.getElementById("preco");
const inputQuantidade = document.getElementById("quantidade");
const botaoCadastrar = document.getElementById("cadastrar");
const produto = document.getElementById("produto");

botaoCadastrar.addEventListener("click", function () {
    const nome = inputNomeProduto.value.trim();
    const preco = parseFloat(inputPreco.value);
    const quantidade = parseInt(inputQuantidade.value);

    if (nome === "") {
        produto.textContent = "O produto precisa ter um nome!";
        return;
    }

    const precoTotal = preco * quantidade;

    produto.innerHTML = `
    <p><i>Produto:</i> ${nome}</p>
    <p><i>Preço:</i> R$ ${preco.toFixed(2)}</p>
    <p><i>Em estoque:</i> ${quantidade}</p>
    <p><i>Valor total do lote:</i> R$ ${precoTotal.toFixed(2)}</p>
    `;
});