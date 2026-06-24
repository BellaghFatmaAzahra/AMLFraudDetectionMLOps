from aml_fraud_detector.logger import logging
from aml_fraud_detector.exception import CustomerException
import sys

logging.info("Bienvenue dans notre log personnalisé")


try:
    a = 1 / 0
except Exception as e:
    logging.info("==== Division par zéro ====")
    raise CustomerException(e, sys)
