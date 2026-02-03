import click

from dobrydo.db import get_session
from dobrydo.models.note import Note


@click.command()
@click.argument("title")
@click.option("--content", "--c", help="Note content")
@click.option("--tags", "--t", help="Tags related to note", multiple=True)
def add(title: str, content: str | None, tags: tuple[str]) -> None:
    """Add a new note."""
    with get_session() as session:
        note: Note = Note(
            title=title,
            content=content,
            tags=list(tags) if tags else None,
        )
        session.add(note)
        session.flush()

        click.echo(f"Added note: {note.title} (ID: {note.id})")


@click.command()
@click.argument("id", type=int)
@click.option("--title", "--ti", help="Note title")
@click.option("--content", "--c", help="Note content")
@click.option("--tags", "--t", help="Tags related to note", multiple=True)
def edit(id: int, title: str | None, content: str | None, tags: tuple[str]) -> None:
    """Edit existing note by ID."""
    with get_session() as session:
        note: Note | None = session.get(Note, id)

        if not note:
            click.echo(f"Note with ID {id} not found.")
            return

        if title:
            note.title: str = title
        if content:
            note.content: str = content
        if tags:
            note.tags: list[str] = list(tags)

        click.echo(f"Edited note: {note.title} (ID: {note.id})")


@click.command(name="list")
def list_notes() -> None:
    """List all notes."""
    with get_session() as session:
        notes: list[Note] = session.query(Note).order_by(Note.created_at.desc()).all()

        if not notes:
            click.echo("No notes found.")
            return

        for note in notes:
            click.echo(f"[{note.id}] {note.title}")


@click.command()
@click.argument("id", type=int)
def info(id: int) -> None:
    """Show note information by ID."""
    with get_session() as session:
        note: Note | None = session.get(Note, id)

        if not note:
            click.echo(f"Error: No note found with ID {id}")
            return

        click.echo(f"Note ID: {note.id}")
        click.echo(f"Title: {note.title}")

        if note.content:
            click.echo(f"\nContent:\n{note.content}")

        click.echo(f"\nCreated: {note.created_at.strftime('%d/%m/%Y %H:%M:%S')}")

        if note.tags:
            click.echo(f"Tags: {', '.join(note.tags)}")


@click.command()
@click.argument("id", type=int)
def delete(id: int) -> None:
    """Delete a note by ID."""
    with get_session() as session:
        note: Note | None = session.get(Note, id)

        if not note:
            click.echo(f"Error: No note found with ID {id}")
            return

        note_title: str = note.title
        session.delete(note)

    click.echo(f"Deleted task: [{id}] {note_title}")
