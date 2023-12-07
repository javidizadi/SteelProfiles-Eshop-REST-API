from logging import getLogger
from typing import List

from kavenegar import KavenegarAPI

from core.config import settings

_logger = getLogger("SMS_API")
_client = KavenegarAPI(settings.SMS_API_KEY.get_secret_value())


class CreditNotEnoughException(Exception):
    pass


class TooManyRequestsException(Exception):
    pass


class ServerBusyException(Exception):
    pass


def _parse_exception(e: Exception):
    section = e.__str__()[15:18]
    match section:
        case "429":
            exception = TooManyRequestsException
        case "409":
            exception = ServerBusyException
        case "418":
            exception = CreditNotEnoughException
        case _:
            exception = e

    _logger.error(exception)


def send_sms(
    receptors: List[str] | str,
    message: str,
    sender: str | None = None,
) -> bool:
    if isinstance(receptors, list):
        receptors = ", ".join(receptors)

    params = {
        "receptor": receptors,
        "message": message,
    }

    if sender:
        params.update({"sender": sender})

    try:
        _client.sms_send(params)
    except Exception as e:
        _parse_exception(e)
        return False
    return True


def send_otp(receptor: str, code: str, via_call: bool = False) -> bool:
    params = {
        "receptor": receptor,
        "template": settings.SMS_OTP_TEMPLATE_NAME,
        "token": code,
        "type": "call" if via_call else "sms",
    }
    try:
        _client.verify_lookup(params)
    except Exception as e:
        _parse_exception(e)
        return False
    return True


def get_remain_credit() -> int | None:
    try:
        return _client.account_info()["remaincredit"]
    except Exception as e:
        _parse_exception(e)
        return None
