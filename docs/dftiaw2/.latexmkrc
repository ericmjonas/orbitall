$pdf_mode = 1;  # pdfLaTeX
$out_dir = 'build';
# Shell escape stays off, so documents can't run commands.
$pdflatex = 'pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error -synctex=1 %O %P';  # %P includes any -usepretex code
@default_files = ('main.tex');
