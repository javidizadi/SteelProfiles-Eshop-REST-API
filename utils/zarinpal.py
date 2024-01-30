from aiohttp import ClientSession
from pydantic import BaseModel
from ujson import dumps as jsonDumps
from ujson import loads as jsonLoads

from core.config import settings

_PAYMENT_REQUEST_EP = "/pg/v4/payment/request.json"
_PAYMENT_VERIFY_EP = "/pg/v4/payment/verify.json"


class PaymentGatewayResponse(BaseModel):
    code: int
    message: str


class PaymentGatewayRequestResponse(PaymentGatewayResponse):
    authority: str | None = None


class PaymentVerificationResult(PaymentGatewayResponse):
    card_hash: str | None = None
    card_pan: str | None = None
    ref_id: int | None = None


class ZarinpalPaymentGatewayService:
    def init(self):
        self._session = ClientSession(
            base_url="https://api.zarinpal.com",
            json_serialize=jsonDumps,
        )

    async def dispose(self):
        await self._session.close()

    async def request_gateway(
        self,
        amount: int,
        description: str,
        mobile: str | None = None,
        email: str | None = None,
        order_id: str | None = None,
    ) -> PaymentGatewayRequestResponse:
        payload = {
            "merchant_id": settings.PAYMENT_GATEWAY_MERCHANT_ID,
            "description": description,
            "amount": amount,
            "currency": settings.PAYMENT_CURRENCY,
            "callback_url": settings.PAYMENT_GATEWAY_CALLBACK_URL.__str__(),
            "metadata": {},
        }
        if mobile:
            payload["metadata"]["mobile"] = mobile
        if email:
            payload["metadata"]["email"] = email
        if order_id:
            payload["metadata"]["order_id"] = order_id

        async with self._session.post(
            url=_PAYMENT_REQUEST_EP, json=payload
        ) as response:
            result = await response.json(loads=jsonLoads)

            if len(result["errors"]):
                result = result["errors"]
            else:
                result = result["data"]

            return PaymentGatewayRequestResponse(**result)

    async def verify_payment(
        self, amount: int, authority: str
    ) -> PaymentVerificationResult:
        payload = {
            "merchant_id": settings.PAYMENT_GATEWAY_MERCHANT_ID,
            "amount": amount,
            "authority": authority,
        }
        async with self._session.post(
            url=_PAYMENT_VERIFY_EP, json=payload
        ) as response:
            result = await response.json(loads=jsonLoads)

            if len(result["errors"]):
                result = result["errors"]
            else:
                result = result["data"]

            return PaymentVerificationResult(**result)


zarinpal_payment_gateway_service = ZarinpalPaymentGatewayService()
