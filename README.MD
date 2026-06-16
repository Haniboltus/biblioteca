Descrição do Tema: Meu sistema resolve a desorganização
das bibliotecas, ajudando na separação dos livros, para 
certificação de que todos estão organizados e "salvos".

Diagrama/Descrição dos Modelos: As 3 tabelas são: livro,
autor, e genero. O genero e autor se conectam com a do livro,
sendo campos para preencher da tabela livro, então para registrar
livro como um todo no banco de dados, temos além do título e 
o ano publicado serem preenchidos, também requer selecionar
um autor e genero já registrado no banco.

Na regra do on_delete eu usei o PROTECT para não permitir que
apaguem um autor que já está vinculado a um livro no
banco de dados, assim impedindo, pois se pudesse apagar 
o autor, o campo dentro dos livros de autor sumiria.