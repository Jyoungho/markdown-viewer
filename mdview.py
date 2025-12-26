#!/usr/bin/env python3
"""
터미널에서 마크다운을 예쁘게 보여주는 뷰어
"""
import sys
from pathlib import Path
import click
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.syntax import Syntax


def read_markdown_file(file_path: str) -> str:
    """마크다운 파일을 읽어옵니다."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        raise click.ClickException(f"파일을 찾을 수 없습니다: {file_path}")
    except Exception as e:
        raise click.ClickException(f"파일을 읽는 중 오류가 발생했습니다: {e}")


@click.command()
@click.argument('file', type=click.Path(exists=True), required=False)
@click.option('--theme', '-t', default='monokai', 
              help='코드 블록 테마 (monokai, github-dark, dracula 등)')
@click.option('--width', '-w', type=int, default=None,
              help='출력 너비 (기본값: 터미널 너비)')
@click.option('--no-panel', is_flag=True,
              help='패널 테두리 없이 출력')
@click.option('--cat', '--no-pager', is_flag=True,
              help='페이저 없이 cat처럼 바로 출력')
@click.option('--watch', is_flag=True,
              help='파일 변경 감지 (개발 중)')
def main(file, theme, width, no_panel, cat, watch):
    """
    터미널에서 마크다운 파일을 예쁘게 보여줍니다.
    
    사용 예시:
    
        mdview README.md
        
        mdview --theme dracula document.md
        
        mdview --width 80 --no-panel notes.md
        
        mdview --cat README.md  # 페이저 없이 바로 출력
    
    파일을 지정하지 않으면 표준 입력(stdin)에서 읽습니다:
    
        cat README.md | mdview
        
        echo "# Hello World" | mdview
    """
    # cat 모드일 때는 페이저 없이 바로 출력
    if cat:
        console = Console(width=width)
    else:
        # 기본 모드는 페이저 사용
        console = Console(width=width, force_terminal=True)
    
    # 파일이 지정되지 않은 경우 stdin에서 읽기
    if file is None:
        if sys.stdin.isatty():
            console.print("[yellow]파일을 지정하거나 stdin으로 입력해주세요.[/yellow]")
            console.print("\n사용법: mdview <파일경로> 또는 cat <파일> | mdview")
            sys.exit(1)
        content = sys.stdin.read()
    else:
        content = read_markdown_file(file)
        # 파일 경로를 헤더로 표시 (cat 모드가 아닐 때만)
        if not cat:
            console.print(f"[dim]📄 {Path(file).absolute()}[/dim]\n")
    
    # 마크다운 렌더링
    md = Markdown(content, code_theme=theme, inline_code_theme=theme)
    
    # cat 모드가 아닐 때는 페이저 사용
    if not cat:
        with console.pager(styles=True):
            if no_panel:
                console.print(md)
            else:
                # 패널로 감싸서 더 예쁘게 표시
                title = f"📖 {Path(file).name}" if file else "📖 Markdown Preview"
                panel = Panel(
                    md,
                    title=title,
                    title_align="left",
                    border_style="blue",
                    padding=(1, 2)
                )
                console.print(panel)
            console.print()  # 마지막 줄바꿈
    else:
        # cat 모드: 페이저 없이 바로 출력
        if no_panel:
            console.print(md)
        else:
            title = f"📖 {Path(file).name}" if file else "📖 Markdown Preview"
            panel = Panel(
                md,
                title=title,
                title_align="left",
                border_style="blue",
                padding=(1, 2)
            )
            console.print(panel)
        console.print()  # 마지막 줄바꿈


@click.command()
@click.argument('files', nargs=-1, type=click.Path(exists=True))
def compare(files):
    """여러 마크다운 파일을 나란히 비교합니다."""
    if len(files) < 2:
        click.echo("최소 2개의 파일이 필요합니다.")
        sys.exit(1)
    
    console = Console()
    from rich.columns import Columns
    
    panels = []
    for file in files:
        content = read_markdown_file(file)
        md = Markdown(content)
        panel = Panel(md, title=Path(file).name, border_style="blue")
        panels.append(panel)
    
    console.print(Columns(panels))


if __name__ == '__main__':
    main()
