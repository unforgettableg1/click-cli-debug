import click

@click.command()
@click.option(
    "--name",
    required=True,
    help="Name of the person"
)
@click.option(
    "--count",
    default=1,
    type=click.IntRange(1, 5),
    show_default=True,
    help="Number of times to greet (1–5)"
)
def hello(name, count):
    click.echo(f"DEBUG → name: {name}")
    click.echo(f"DEBUG → count: {count}")

    for _ in range(count):
        click.echo(f"Hello {name}!")

    click.echo("Command executed successfully")


if __name__ == "__main__":
    hello()




