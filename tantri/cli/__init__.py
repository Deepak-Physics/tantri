import click
import logging
import tantri

_logger = logging.getLogger(__name__)

LOG_PATTERN = "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"


def _set_up_logging(filename):
	handlers = [logging.StreamHandler()]
	if filename is not None:
		handlers.append(logging.FileHandler(filename)) # type: ignore idk what the typing issue is
	logging.basicConfig(
		level=logging.DEBUG,
		format=LOG_PATTERN,
		handlers=handlers,
	)
	logging.getLogger("pdme").setLevel(logging.INFO)
	logging.captureWarnings(True)


@click.group()
@click.option("--log", help="Enable logging to stream only", is_flag=True, default=False)
@click.option("--log-file", help="A filename to use for logging (implies --log)")
@click.version_option(tantri.get_version())
def cli(log, log_file):
	if log or (log_file is not None):
		# log file has been provided, let's log
		_set_up_logging(log_file)
	_logger.info("cli")


@cli.command()
@click.option("--dipoles-file", default="dipoles.json", help="Filename containing json array of dipoles")
@click.option("--dots-file", default="dots.json", help="Filename containing json array of dots")
def hello(dipoles_file, dots_file):
	_logger.info("in hello")
	_logger.info(f"Received parameters [dipoles_file: {dipoles_file}] and [dots_file: {dots_file}]")
	click.echo("in hello")
