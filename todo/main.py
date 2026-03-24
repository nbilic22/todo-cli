import click
from .storage import init_db, add_task, get_all_tasks, complete_task, delete_task
from .models import Task

@click.group()
def cli():
    """CLI To-Do menadžer"""
    init_db()

@cli.command()
@click.argument("title")
@click.option("--priority", "-p", default="medium",
              type=click.Choice(["low", "medium", "high"]), show_default=True)
def add(title, priority):
    """Dodaj novi zadatak."""
    task_id = add_task(Task(title=title, priority=priority))
    click.echo(f"✅ Dodano (ID {task_id}): {title} [{priority}]")

@cli.command("list")
@click.option("--done", is_flag=True, help="Prikaži samo završene")
@click.option("--pending", is_flag=True, help="Prikaži samo aktivne")
def list_tasks(done, pending):
    """Prikaži zadatke."""
    filter_done = True if done else (False if pending else None)
    tasks = get_all_tasks(filter_done)
    if not tasks:
        click.echo("Nema zadataka.")
        return
    for t in tasks:
        status = "✓" if t.done else "○"
        p_color = {"high": "red", "medium": "yellow", "low": "green"}[t.priority]
        priority_label = click.style(f"[{t.priority}]", fg=p_color)
        click.echo(f"  {status} [{t.id}] {t.title} {priority_label}")

@cli.command()
@click.argument("task_id", type=int)
def done(task_id):
    """Označi zadatak kao završen."""
    if complete_task(task_id):
        click.echo(f"Zadatak {task_id} završen!")
    else:
        click.echo(f"Zadatak {task_id} ne postoji.", err=True)

@cli.command()
@click.argument("task_id", type=int)
def delete(task_id):
    """Obriši zadatak."""
    if delete_task(task_id):
        click.echo(f"Zadatak {task_id} obrisan.")
    else:
        click.echo(f"Zadatak {task_id} ne postoji.", err=True)

if __name__ == "__main__":
    cli()