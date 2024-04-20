import click
import logging
import tantri

_logger = logging.getLogger(__name__)

LOG_PATTERN = "%(asctime)s | %(levelname)-7s | %(name)s | %(message)s"


def _set_up_logging(filename):
	logging.basicConfig(
		level=logging.DEBUG,
		format=LOG_PATTERN,
		handlers=[logging.StreamHandler(), logging.FileHandler(filename)],
	)
	logging.getLogger("pdme").setLevel(logging.INFO)
	logging.captureWarnings(True)


@click.group()
@click.version_option(tantri.get_version())
@click.option("--log-file", help="A filename to use for logging")
def cli(log_file):
	print("hi")
	if log_file is not None:
		# log file has been provided, let's log
		_set_up_logging(log_file)
	_logger.info("cli")


@cli.command()
def hello():
	_logger.info("in hello")
	print("in hello")
