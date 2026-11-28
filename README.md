# Documented currency claims audit

This offline tool compares documentation with static Python call patterns. It does not execute the inspected project or perform network requests. Results are heuristics, not proof of behavior.

## Usage

```sh
python3 -m currency_code_validation_claim_audit --version
python3 -m currency_code_validation_claim_audit audit . --json
currency-code-validation-claim-audit audit . --verbose --ignore build --fail-on medium
python3 -m unittest discover
```

The root README and Markdown files under a docs directory are scanned, excluding fenced blocks. Python sources are parsed without execution; test calls are tracked separately. Repeat `--ignore PREFIX` to exclude path prefixes. The default failure threshold is HIGH; choose `--fail-on medium` to include MEDIUM. Exit status is 0 for a pass, 2 for findings at the threshold, and 1 for usage or I/O errors.

## Findings

```
documented-currency-code-validation-claim-false
documented-no-currency-code-validation-claim-false
```

A positive assertion without production evidence is HIGH, or MEDIUM when evidence occurs only in tests. A negative assertion with production evidence is HIGH. A negative assertion with no source evidence passes.

## Matched phrases

```text
validate currency code
validates currency code
validating currency code
currency code validation
currency code validations
currency code validator
currency code validation check
currency code check
check currency code
verify currency code
currency code verification
currency code is valid
currency code is invalid
valid currency code
invalid currency code
currency code validity
currency code format validation
validate currency code format
currency code length validation
currency code character validation
is valid currency code
is currency code valid
currency code validation library
currency code validation function
currency code validation tool
checks currency code
checking currency code
verifies currency code
verifying currency code
currency code checker
validate iso 4217 currency code
validates iso 4217 currency code
validating iso 4217 currency code
iso 4217 currency code validation
iso 4217 currency code validations
iso 4217 currency code validator
iso 4217 currency code validation check
iso 4217 currency code check
check iso 4217 currency code
verify iso 4217 currency code
iso 4217 currency code verification
iso 4217 currency code is valid
iso 4217 currency code is invalid
valid iso 4217 currency code
invalid iso 4217 currency code
iso 4217 currency code validity
iso 4217 currency code format validation
validate iso 4217 currency code format
is valid iso 4217 currency code
iso 4217 currency code validation library
no currency code validation
does not validate currency code
no currency code validator
no currency code validation check
does not support currency code validation
without currency code validation
currency code validation not supported
currency code validation not available
cannot validate currency code
cannot check currency code
does not check currency code
no currency code check
does not verify currency code
no currency code verification
currency code validation not implemented
does not validate currency code format
no iso 4217 currency code validation
does not validate iso 4217 currency code
no iso 4217 currency code validator
iso 4217 currency code validation not supported
cannot validate iso 4217 currency code
does not verify iso 4217 currency code
no iso 4217 currency code verification
iso 4217 currency code validation not implemented
```

```text
currency code
iso 4217
iso
currency
code
symbol
usd
digits
```

## Phrase hazards

```text
validate currency code
```

The bare phrase above can describe a manual runbook step.

```text
currency code validation
```

The bare phrase above can describe a roadmap feature.

```text
currency code validator
```

The bare phrase above can describe a hosted web page.

```text
currency code check
```

The bare phrase above can describe a field-presence lint rule.

```text
check currency code
```

The bare phrase above can describe a manual runbook step.

```text
verify currency code
```

The bare phrase above can describe a visual account confirmation.

```text
currency code validation check
```

The bare phrase above can describe a field-presence check.

```text
valid currency code
```

The bare phrase above can appear as example output.

```text
currency code is valid
```

The bare phrase above can appear as example error text.

```text
currency code is invalid
```

The bare phrase above can name a configuration flag or column.

```text
currency code validity
```

The bare phrase above can describe a format without code.

```text
currency code format validation
```

The bare phrase above can describe a shape-only check.

```text
validate currency code format
```

The bare phrase above can name a specification section.

```text
validate iso 4217 currency code
```

The bare phrase above can describe a manual runbook step.

```text
iso 4217 currency code validation
```

The bare phrase above can describe a manual runbook step.

```text
check iso 4217 currency code
```

The bare phrase above can describe a manual runbook step.

```text
verify iso 4217 currency code
```

The bare phrase above can name a specification section.

```text
iso 4217 currency code check
```

The bare phrase above can name a reference-data checklist item.

```text
iso 4217 currency code validation check
```

The bare phrase above can describe a result from an external platform.

```text
iso 4217 currency code validator
```

The bare phrase above alone names a string without judging it.

```text
currency code
```

The bare phrase above alone does not claim a judgement.

```text
iso 4217
```

The bare phrase above alone does not claim a judgement.

```text
iso
```

The bare phrase above alone does not claim a judgement.

```text
currency
```

The bare phrase above alone does not claim a judgement.

```text
code
```

The bare phrase above alone does not claim a judgement.

```text
symbol
```

The bare phrase above alone does not claim a judgement.

```text
usd
```

The bare phrase above alone does not claim a judgement.

```text
digits
```

The bare phrase above alone does not claim a judgement.

## Differentiation

The following neighbouring families are outside the scope of this audit:

fetching a currency record over the network (the registry-lookup family).
reading a currency code out of text or a document (the extraction family).
assigning a new currency code to a string (the assignment family).
looking a currency code up in a registry table (the currency-code-lookup family).
building a money object from any code (the moneyed family).
checking whether a string is a currency symbol (the currency-symbol family).
formatting an amount in a currency (the currency-formatting family).
converting an amount between currencies (the currency-conversion family).
fetching an exchange rate (the exchange-rate family).
checking whether a string is a well-formed country code string (the country-code-validation family).
checking whether a securities identifier string is well-formed (the isin family).
looking up a securities identifier's record (the isin-record-query family).
reading a securities identifier out of a document (the isin-extraction family).
checking whether a nine-character securities identifier string is well-formed (the cusip family).
checking whether a financial instrument identifier string is well-formed (the figi family).
looking up a financial instrument identifier's record (the figi-record-query family).
reading a financial instrument identifier out of a document (the figi-extraction family).
checking whether a bank account number passes the IBAN check digit (the iban-validation family).
checking whether a stock-exchange identifier string is well-formed (the sedol family).
checking whether input is checked at all (the generic validation family).
checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the ISBN-validation family).
checking whether a serial number passes the ISSN check digit (the ISSN-validation family).
checking whether a universally unique identifier string is well-formed (the UUID-validation family).
checking whether a version string is a well-formed semantic version (the semver-validation family).
checking whether a hardware address string is well-formed (the MAC-address-validation family).
checking whether a business identifier code string is well-formed (the BIC-validation family).
checking whether a cron-expression string is well-formed (the cron-expression-validation family).
turning a cron-expression string into a human-readable sentence (the cron-expression-description family).
checking whether anything runs on a schedule (the scheduled-execution family).
checking whether a date string is well-formed (the date-validation family).
checking whether a call times out (the timeout family).
checking whether a payment is processed (the payment-processing family).
reading a card number out of a document (the credit-card-extraction family).
checking whether a user is authenticated (the auth family).
hashing a password (the password-hashing family).
generating a password (the password-generation family).
encrypting a PDF (the PDF-encryption family).
sending an email (the email-sending family).
sending a text message (the SMS-sending family).
reading data out of a document (the document-extraction family).
scanning a barcode (the barcode-scanning family).
checking whether an email address is well-formed (the email-validation family).
checking whether a phone number is well-formed (the phone-validation family).
checking whether a password is strong (the password-strength family).
checking whether a document matches a JSON Schema (the JSON-Schema-validation family).
checking whether a card number is well-formed (the credit-card-validation family).
checking whether a domain name is well-formed (the domain-validation family).
checking whether a URL is well-formed (the URL-validation family).
checking whether an IP address is well-formed (the IP-validation family).
parsing JSON (the JSON-parsing family).
matching a regular expression (the regex family).
parsing a URL (the URL-parsing family).
fetching a URL (the URL-fetching family).
resolving a domain name (the DNS family).
generating a barcode (the barcode-generation family).
reading an account number out of a document (the account-extraction family).
reading a vehicle identification number out of a document (the VIN-extraction family).
decoding a vehicle identification number (the VIN-decoding family).
looking up a vehicle identification number's history (the VIN-history-lookup family).
checking whether a hex color string is well-formed (the hex-color-validation family).
checking whether a researcher identifier string is well-formed (the ORCID-validation family).
checking whether a name identifier string is well-formed (the ISNI-validation family).
checking whether a chemical registry number string is well-formed (the CASRN-validation family).
checking whether a device identifier string is well-formed (the IMEI-validation family).
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).
checking whether a music number string is well-formed (the ISMN-validation family).
checking whether an audiovisual number string is well-formed (the ISAN-validation family).
checking whether a release identifier string is well-formed (the GRid-validation family).
checking whether a barcode number string is well-formed (the EAN-validation family).
checking whether a serial number string is well-formed (the generic-serial-number family).
checking whether a recording code string is well-formed (the ISRC-validation family).
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).
checking whether a Tron address string is well-formed (the Tron-address-validation family).
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).
checking whether a transaction hash string is well-formed (the transaction-hash-validation family).
checking whether a private key string is well-formed (the private-key-validation family).
looking up a balance or transactions on a block explorer (the block-explorer family).
generating an address (the address-generation family).
reading an address out of a document (the address-extraction family).
confirming receipt of a payment (the payment-receipt family).
reading a spreadsheet (the spreadsheet-reading family).
generating a spreadsheet (the spreadsheet-generation family).
reading a Word document (the Word-reading family).
generating a Word document (the Word-generation family).
reading a presentation (the presentation-reading family).
generating a presentation (the presentation-generation family).
extracting text from a PDF (the PDF-extraction family).
generating a PDF (the PDF-generation family).
merging PDFs (the PDF-merging family).
splitting a PDF (the PDF-splitting family).
rotating a PDF (the PDF-rotation family).
filling a PDF form (the PDF-form-filling family).
watermarking a PDF (the PDF-watermarking family).
redacting a PDF (the PDF-redaction family).
compressing a PDF (the PDF-compression family).
annotating a PDF (the PDF-annotation family).
checking whether a container number string is well-formed (the container-number-validation family).
checking whether a library identifier string is well-formed (the ISIL-validation family).
checking whether a ship number string is well-formed (the IMO-validation family).
checking whether a subscriber identity string is well-formed (the IMSI-validation family).
checking whether a tax identifier string is well-formed (the VATIN-validation family).

## Limitations

A name lookup returns a name and never judges a code.
A moneyed Currency call accepts any code and never judges it.
A network fetch asks a service for a record and never judges a string.
A direct pattern match is a shape check, not a library judgement.
An ISIN call judges a securities identifier string and is not recognised.
A CUSIP call judges a securities identifier string and is not recognised.
An IBAN call judges a bank account identifier string and is not recognised.
A FIGI call judges a financial instrument identifier string and is not recognised.
The stdnum package does not provide the relevant route.
The idutils package does not provide the relevant route.
Strings, comments, imports and bare references do not establish a call.
Syntax errors prevent source evidence.
Calls split across modules do not combine into evidence.
A subprocess invocation does not count.
Roadmap, changelog and TODO prose can produce claims without implemented code.
A lookup never establishes whether a code is currently in circulation.
XXX is a valid code: the no-currency code is assigned numeric 999.
There is no check character on a currency code.
Lowercase letters fail two routes and pass one.
A two-letter code fails every route.
A four-letter code fails every route.
A leading space fails every route.
A trailing space fails every route.
A numeric code is not an alpha-3 code.
An empty string fails every route.
A parsing call raises an error on invalid input instead of judging it.
Non-string input is rejected by every route.
A bare length check does not judge a currency code string.
A symbol passes only when symbol checking is enabled.
The validators route rejects XXX while the other routes accept it.
The validators route rejects XAU while the other routes accept it.
A get call counts even when its None result is never checked.
A symbol-only claim is not a code claim.
A country code judgement says nothing about a currency code.
A code with a digit fails every route.
An unknown code fails every route.
A name lookup returning the input unchanged never judges it.

The recognized predicate returns true or a validation error; lookup raises on failure, get returns None, and the enum constructor raises on failure.
The predicate is case-sensitive by default with an ignore-case option; the database lookup is case-insensitive and the enum constructor is case-sensitive.
The database lookup accepts numeric 840 while the predicate and enum constructor reject it; the database get form with alpha_3 also rejects it.
A call with symbol checking enabled may accept a glyph.
Dead code counts, dynamic calls are missed, and aliases are tracked within each file only.
A local function or method can shadow a route, and locally rebound imported bases are ignored.
The generic checker name has a matched documentation counterpart, unlike the analogous names in the SWH, ARK, ROR, ISO 6346, ISO 11649, CFI, DOI, arXiv, PMID, PMCID and ISIL families.
A hand-written set, uppercase check, subprocess, or numeric-only lookup does not establish a recognized call.
A get call must use the alpha_3 keyword; its result need not be checked.
No recognized library route fetches a registry over the network.
