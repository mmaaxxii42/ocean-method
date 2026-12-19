# Referral mechanisms, lightest first

Add one only when the trigger in the skill is met. Before that, ask for a name.

## 1. A code said out loud

- The customer tells a friend to mention their name.
- The builder writes the referrer in the `note` column of the sale's row in `asks.csv`.
- Works for anything sold in person or by conversation. Costs nothing to set up.

## 2. A promotion code per customer

For anything paid through a payment link. No code to write.

- In the payment provider, create one promotion code per referring customer, for example `MARTA10`, giving the friend a stated discount. On Stripe Payment Links, promotion codes have to be switched on for the link first.
- The link can carry the code so it is filled in already: add `?prefilled_promo_code=MARTA10` to a Stripe payment link. The buyer can still change it.
- The provider's dashboard shows how many times each code was used. That count is the referral count.
- Give the referrer their reward by hand when a code is used: a free month, a credit, or a payment.

## 3. A personal link

For products with a webhook.

- A Stripe payment link accepts `?client_reference_id=CODE`: letters, digits, dashes and underscores, up to 200 characters. It arrives in the `checkout.session.completed` event after payment. Put nothing secret or personal in it.
- The builder needs a way to read the result: with a bare payment link, someone has to read the event.

## The reward

- One plain sentence, on the page and in the message: "Send a restaurant my way and your next month is free."
- A reward the builder can afford on every sale. Check it against the share kept in `success.md`.
- Paid promptly, without the customer having to ask.
- If rewards are money, the builder checks how to invoice and declare them where they live. This is not tax advice.

## Honesty rules

- Say that the referrer gets something. A recommendation that hides a reward is a hidden advert in many countries.
- No fake scarcity on codes, no invented "others near you joined".
- Stop a code that is being shared on coupon sites: it measures nothing.

Sources for the Stripe link details, read 18 Nov 2026: `https://docs.stripe.com/payment-links/url-parameters` and `https://docs.stripe.com/payment-links/customize`. Check them again before relying on a parameter.
