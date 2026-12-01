# Fidelity Policy Scan — Code of Ethics for Personal Investing (Fund Access Version)

*Scanned Oct 24, 2026 by Remy from the public SEC filing of Fidelity's Code of Ethics (Fund Access Version), https://www.sec.gov/Archives/edgar/data/917286/000113322825002995/ftdf-efp15119_ex99p1.htm — the version Fidelity files for its funds under SEC Rule 17j-1.*

**IMPORTANT CAVEAT:** This is the *Fund Access Version*. Which version governs Shravan depends on the role the Ethics Office assigns him at onboarding (he starts Nov 2, 2026, Asset Management / ICE team). Everything below is the structure and the provisions that matter for Quant Lab — he must confirm his assigned version matches, and send Remy the actual document so it can be diffed against this scan. Shravan double-checks the final read (his plan, Oct 24).

## The provisions that matter

### 1. Acknowledgment & disclosure (first 10 days)
- Acknowledge the Code promptly — all employees acknowledge within **10 days** of receipt; annual certification after that.
- Within **10 days of hire / being notified this version applies**: disclose **all securities accounts** (his and covered persons') and all covered-securities holdings; submit the most recent statement for each non-Fidelity account (statements no more than 45 days old).
- Quarterly Trade Verification each quarter; new accounts disclosed promptly via Account Disclosure Form (MyCompliance.fmr.com).

### 2. Where accounts must live
- **Covered accounts must be maintained at Fidelity Brokerage Services (FBS).** External covered accounts require **prior written Ethics Office approval** under listed exceptions (e.g., products FBS doesn't provide, discretionary managed accounts, ESOP/ESPP, automatic investment plans). Approval is expressly **not** granted for "ancillary account features or promotional offers."
- Exception: accounts at **Digital Brokerage Services LLC (DBS)** need no approval.
- Practical consequence if this version applies to him: a Robinhood brokerage account is a covered account — it would need disclosure and either transfer to FBS or an approved exception. His existing Fidelity taxable account is already in the right place. (Capital One is a bank account, not a securities account.)

### 3. Pre-clearance — and the ETF exemption (the big one)
- Default rule: pre-clear **every** covered-security trade in advance via the Fidelity Global Pre-Clearance System (preclear.fmr.com internal / preclear.fidelity.com external). Approval is valid only for that market session.
- **Exempt from pre-clearance:** shares of Fidelity funds; **ETFs** (but single-stock ETFs are restricted — do not trade them); index-based options/futures (e.g., S&P 500 index); gifts/donations; automatic dividend reinvestment; a few others.
- Also exempt with prior written Ethics approval: trades in an approved discretionary managed account, or trades under an **automatic investment plan whose details were disclosed to the Ethics Office in advance**.

### 4. The 60-Day Rule — and the index-ETF exemption
- For covered securities: any sale is matched against purchases of the same security in the prior 60 days; **gains on matched trades must be surrendered.** No offset for losses or taxes. (Options have detailed matching rules; short-dated option premiums are surrendered.)
- **Exempt from the 60-Day Rule:** Fidelity funds; discretionary managed accounts; disclosed automatic investment plans; and **transactions in options/futures on, or ETFs that track, a list of major indexes — including the S&P 500**, Dow, NASDAQ-100, Russell 1000/2000/3000, MSCI EAFE/EM, etc.
- **SPY tracks the S&P 500 → SPY trades fall in the exempt bucket under this version.**

### 5. What "automatic investment plan" does NOT cover
- The definition covers programs like direct purchase plans, DRIPs, employee comp plans — and **expressly excludes "a schedule of automated transactions in covered securities in a covered account which is established and controlled by you."** A self-built trading bot/schedule is not an exempt automatic plan just because it's automated. (Quant Lab doesn't need this exemption for SPY — see §3/§4 — but nobody should assume it exists.)

### 6. Other rules worth knowing
- **Excessive trading:** more than 60 "block trades" in covered securities per quarter across covered accounts draws Ethics scrutiny. (Quant Lab's systems trade a handful of times per year — nowhere near.)
- **Prohibited:** trading restricted securities; IPOs; investment clubs; hedge funds / alternative vehicles (unless Fidelity-issued); short positions exceeding shares held in the account; trading a security within 2 business days after a Fidelity research note on it; portfolio-manager-specific rules (7-day window around your own funds' trades) apply to PMs, not to him.
- Ethics Office Service Line: **617-563-5566 / 800-580-8780**.

## What this means for Quant Lab (plain version)

IF Shravan's assigned Code matches this version, the Project 1 system (occasional SPY buys/sells in a Fidelity account) sits in the Code's most permissive bucket: no pre-clearance needed for ETF trades, no 60-day surrender on an S&P 500 ETF, trade count far below scrutiny levels. The binding obligations are administrative: disclose every securities account within 10 days, keep covered accounts at Fidelity (Robinhood is the problem child), complete the quarterly verifications and annual certification. None of that is a reason to trade — the Rule 1 gates (backtest + 3 months paper + joint review) still stand on their own — but it removes the fear that the policy makes a simple ETF system impossible.

## Verify list (against the version Ethics assigns him)
1. Which Code version applies to him (Fund Access vs another)?
2. Are the ETF pre-clearance exemption and the S&P-500-ETF 60-Day exemption worded the same?
3. Covered-account rule: is Robinhood required to move/close, or does an exception fit?
4. Any Asset-Management-specific addendum for ICE/compliance staff (e.g., stricter rules for people who build compliance systems)?
5. Deadlines as assigned to him: acknowledgment + account disclosure dates.
