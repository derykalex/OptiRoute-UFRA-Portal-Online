# Git e GitHub — Windows
Instale Git, abra a pasta extraída no VS Code e use o terminal. Crie um repositório vazio no GitHub, inicialmente privado.

```bash
git init -b main
git add .
git commit -m "chore: registrar prototipo ACO 3.0"
git remote add origin https://github.com/SEU-USUARIO/OptiRoute-UFRA-ACO.git
git push -u origin main
git tag v3.0.0
git push origin v3.0.0
```
Configure nome e e-mail do Git se solicitado. Convide colegas em Settings > Collaborators. Cada integrante clona o repositório e cria sua branch.

```bash
git switch main
git pull
git switch -c estudo/feromonios
git add .
git commit -m "docs: explicar evaporacao"
git push -u origin estudo/feromonios
```
Abra um Pull Request no GitHub e solicite revisão. Não mova os arquivos originais sem atualizar links e scripts. A publicação em Pages depende da visibilidade e do plano.
