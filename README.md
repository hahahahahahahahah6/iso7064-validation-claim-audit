# Check-character claim audit

The audit tool examines documentation claims and Python source without executing the inspected code.

```
iso7064-validation-claim-audit audit [repo] --json
```

```
documented-iso7064-validation-claim-false
documented-no-iso7064-validation-claim-false
```

## Behaviour

The audit reads docs prose and Python source from one root directory.
Docs prose means the root README file plus any Markdown file under a docs path.
Fenced code blocks are excluded from docs prose.
Inline code counts as docs prose.
Text is lowercased before matching.
Contractions are expanded before matching.
Hyphens become spaces before matching.
Whitespace is collapsed before matching.
Matching uses word boundaries and exact wording only.
Longer wordings win over shorter ones.
Alphabetical order breaks ties between equal-length wordings.
Negative wordings are removed before positive wordings are checked.
Source evidence comes from Python files parsed with ast.
Source files are never executed during an audit.
Symlinked files and directories are excluded.
Files under fixtures, docs, or examples paths are excluded from production evidence.
Test files are excluded from production evidence.
Test evidence counts separately from production evidence.
Syntax-invalid files give no evidence.
Each evidence route must sit in one module.
Local definitions shadow imports of the same name.
A name bound by a with statement counts as bound.
A plain assigned variable as a call base counts as evidence.
An imported name that was rebound in the module does not count.
The standard library routes judge strings of any length.
The route judges the string exactly as given.
No compacting happens before judging.
Surrounding whitespace is not stripped.
Spaces and hyphens are not removed.
There is no length leg.
The format leg requires characters from the alphabet.
The checksum leg requires the accumulated value to be one.
Each system starts its running value at a fixed value.
A hand-rolled loop needs its system signals to count.
Every prefix yields some check digit.
The all-zero string fails every library rule.
A single one passes every library rule.
Only two systems take an alphabet argument.
The computing route never judges anything on its own.
The summing route never judges anything on its own.
No birth-date extraction exists on any library module.
No sex extraction exists on any library module.
No masking route exists on any library module.
No online lookup exists on any library module.
No card-number-named call judges the same rule.
A brand-named call judges a different code.
A plain import of the top package binds nothing.
The audit runs offline with no network use.
The audit writes nothing outside the requested output.
The audit sends no telemetry.
Exit code zero means the audit passed.
Exit code two means findings reached the fail threshold.
Exit code one means a usage or input-output error.
No bare package route exists for this family.

## Differentiation

checking whether input is checked at all (the generic validation family)
checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
checking whether a version string is a well-formed semantic version (the semver-validation family)
checking whether a hardware address string is well-formed (the MAC-address-validation family)
checking whether a business identifier code string is well-formed (the BIC-validation family)
checking whether a cron-expression string is well-formed (the cron-expression-validation family)
turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
checking whether anything runs on a schedule (the scheduled-execution family)
checking whether a date string is well-formed (the date-validation family)
checking whether a call times out (the timeout family)
checking whether a payment is processed (the payment-processing family)
reading a card number out of a document (the credit-card-extraction family)
checking whether a user is authenticated (the auth family)
hashing a password (the password-hashing family)
generating a password (the password-generation family)
encrypting a PDF (the PDF-encryption family)
sending an email (the email-sending family)
sending a text message (the SMS-sending family)
reading data out of a document (the document-extraction family)
scanning a barcode (the barcode-scanning family)
checking whether a password is strong (the password-strength family)
checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
checking whether a domain name is well-formed (the domain-validation family)
checking whether a web address is well-formed (the URL-validation family)
checking whether an IP address is well-formed (the IP-validation family)
parsing JSON (the JSON-parsing family)
matching a regular expression (the regex family)
parsing a URL (the URL-parsing family)
fetching a URL (the URL-fetching family)
resolving a domain name (the DNS family)
generating a barcode (the barcode-generation family)
reading an account number out of a document (the account-extraction family)
reading a vehicle identification number out of a document (the VIN-extraction family)
decoding a vehicle identification number (the VIN-decoding family)
looking up a vehicle identification number's history (the VIN-history-lookup family)
checking whether a hex color string is well-formed (the hex-color-validation family)
checking whether a chemical registry number string is well-formed (the CASRN-validation family)
checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an iso7064 string)
looking up a securities identifier's record (the ISIN-record-query family)
reading a securities identifier out of a document (the ISIN-extraction family)
checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an iso7064 string)
checking whether a device identifier string is well-formed (the IMEI-validation family)
checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
checking whether a music number string is well-formed (the ISMN-validation family)
checking whether an audiovisual number string is well-formed (the ISAN-validation family)
checking whether a release identifier string is well-formed (the GRid-validation family)
checking whether a serial number string is well-formed (the generic-serial-number family)
checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
looking up a financial instrument identifier's record (the FIGI-record-query family)
reading a financial instrument identifier out of a document (the FIGI-extraction family)
checking whether a recording code string is well-formed (the ISRC-validation family)
checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
checking whether a Tron address string is well-formed (the Tron-address-validation family)
checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
checking whether a private key string is well-formed (the private-key-validation family)
looking up a balance or transactions on a block explorer (the block-explorer family)
generating an address (the address-generation family)
reading an address out of a document (the address-extraction family)
confirming receipt of a payment (the payment-receipt family)
reading a spreadsheet (the spreadsheet-reading family)
generating a spreadsheet (the spreadsheet-generation family)
reading a Word document (the Word-reading family)
generating a Word document (the Word-generation family)
reading a presentation (the presentation-reading family)
generating a presentation (the presentation-generation family)
reading a PDF (the PDF-reading family)
generating a PDF (the PDF-generation family)
splitting a PDF (the PDF-splitting family)
rotating a PDF (the PDF-rotation family)
filling a PDF form (the PDF-form-filling family)
watermarking a PDF (the PDF-watermarking family)
redacting a PDF (the PDF-redaction family)
compressing a PDF (the PDF-compression family)
annotating a PDF (the PDF-annotation family)
checking whether a container number string is well-formed (the container-number-validation family)
checking whether a ship number string is well-formed (the IMO-validation family)
checking whether a subscriber identity string is well-formed (the IMSI-validation family)
checking whether a tax identifier string is well-formed (the VATIN-validation family)
checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
checking whether a classification string is well-formed (the classification-validation family)
checking whether a six-character classification string is well-formed (the CFI-validation family)
checking whether a string is a well-formed digital object identifier string (the doi family)
checking whether a string is a well-formed handle-system string (the handle family)
checking whether a string is a well-formed archival resource key (the ark family)
checking whether a string is a well-formed preprint identifier string (the arxiv family)
checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit iso7064 string without judging anything about it)
checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
checking whether a string is a well-formed researcher identifier string (the orcid family)
checking whether an 11-digit Croatian personal identification number string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with the same ISO 7064 MOD 11,10 check digit and no repeat rule and no first-digit rule, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer has two weighted mod-11 check digits and a date leg, and judging one says nothing about an iso7064 string)
checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR has a single weighted mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10- or 12-digit Russian taxpayer number string is well-formed (the INN-validation family — an INN has a weighted mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN has a mod-11-mod-10 or mod-13 check digit, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik has two weighted mod-10 check digits, and judging one says nothing about an iso7064 string)
checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar has a single dihedral-group check digit, and judging one says nothing about an iso7064 string)
checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC has a weighted mod-31 check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Australian company identifier string is well-formed (the ACN-validation family — an ACN has a single mod-10 weighted check digit, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Australian business identifier string is well-formed (the ABN-validation family — an ABN has two mod-89 check digits at the front, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN has a different weighted check, and judging one says nothing about an iso7064 string)
checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT has a mod-11 check digit that can be the letter K, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF has two mod-11 check digits, and judging one says nothing about an iso7064 string)
checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ has a different check-digit algorithm at a different length, and judging one says nothing about an iso7064 string)
checking whether a 10- or 11-digit German Steuernummer string is well-formed (the Steuernummer-validation family — a Steuernummer has per-state structure and no repeat rule, and it accepts the probe '36574261890' with an incorrect check digit, the all-zero '00000000000', and the short '3657426180', so judging one says nothing about an iso7064 string)
checking whether a 9-digit German VAT number string is well-formed (the USt-IdNr family — a USt-IdNr has the same ISO 7064 MOD 11,10 check but a 'DE' prefix and a different length, and judging one says nothing about an iso7064 string)
checking whether a German business identification number string is well-formed (the W-IdNr family — a W-IdNr is 'DE' + 9 digits + '-' + a 5-digit distinguishing number, and judging one says nothing about an iso7064 string)
checking whether an 11-digit German tax number string is well-formed (the idnr family — an IdNr is an 11-digit German tax number with a repeat rule and a single ISO 7064 MOD 11,10 check digit and no date leg, and judging one says nothing about an iso7064 string; the R345 family)
checking whether an 11-character Finnish personal identity code string is well-formed (the HETU-validation family — a HETU has a date leg, a century sign, an individual-number range, and a mod-31 check character, and judging one says nothing about an iso7064 string; the R346 family)
checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — an RRN has a date leg, a place leg, and a single mod-11 weighted check digit, and judging one says nothing about an iso7064 string; the R347 family)
checking whether an 8-digit Ukrainian company code string is well-formed (the EDRPOU-validation family — an EDRPOU code has a mod-11 weighted check digit under a different weight rule, and judging one says nothing about an iso7064 string; the R348 family)
checking whether an 11-digit Argentine tax code string is well-formed (the CUIT-validation family — a CUIT has a mod-11 check digit under weights five, four, three, two, seven, six, five, four, three, and two, plus a type-prefix leg, and judging one says nothing about an iso7064 string; the R349 family)
checking whether a 9-digit Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Danish personal number string is well-formed (the CPR-validation family — a CPR number has a mod-11 check digit and a date leg, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Norwegian account number string is well-formed (the kontonr-validation family — a kontonr has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13-digit trade item number string is well-formed (the EAN-validation family — an EAN is a GTIN with a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10- or 13-digit book number string is well-formed (the ISBN-validation family — an ISBN has a mod-10 or mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an 8-digit serial publication number string is well-formed (the ISSN-validation family — an ISSN has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 16-digit researcher identifier string is well-formed (the ISNI-validation family — an ISNI has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a textual work identifier string is well-formed (the ISTC-validation family — an ISTC has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a life-science identifier string is well-formed (the LSID-validation family — an LSID is a URN with no check digit, and judging one says nothing about an iso7064 string)
checking whether a virtual authority file identifier string is well-formed (the VIAF-validation family — a VIAF identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether a string is a well-formed GND identifier string (the GND-validation family — is_gnd matches none of the five iso7064 probes, so it is not even a false friend here, and judging one says nothing about an iso7064 string)
checking whether a research organisation identifier string is well-formed (the ROR-validation family — a ROR identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether a research resource identifier string is well-formed (the RRID-validation family — an RRID has no check digit, and judging one says nothing about an iso7064 string)
checking whether a Wikidata identifier string is well-formed (the Wikidata-validation family — a Wikidata Q-identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether an OpenAlex identifier string is well-formed (the OpenAlex-validation family — an OpenAlex identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether a HAL archive identifier string is well-formed (the HAL-validation family — a HAL identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether an Ensembl gene identifier string is well-formed (the Ensembl-validation family — an Ensembl identifier has no check digit, and judging one says nothing about an iso7064 string)
checking whether a uniform resource name string is well-formed (the URN-validation family — a URN has no check digit, and judging one says nothing about an iso7064 string)
checking whether a persistent URL string is well-formed (the PURL-validation family — a PURL has no check digit, and judging one says nothing about an iso7064 string)
checking whether a SHA-1 hash string is well-formed (the SHA1-validation family — a SHA-1 hash is 40 hex characters with no check digit, and judging one says nothing about an iso7064 string)
checking whether a UUID string is well-formed (the UUID-validation family — a UUID has a version and variant layout with no check digit, and judging one says nothing about an iso7064 string)
checking whether an email address string is well-formed (the email-validation family — an email address has no check digit, and judging one says nothing about an iso7064 string)
checking whether a phone number string is well-formed (the phone-validation family — an E.164 phone number has no check digit, and judging one says nothing about an iso7064 string)
checking whether a 6-digit UK bank sort code string is well-formed (the sort-code-validation family — a sort code is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit US bank routing number string is well-formed (the routing-number-validation family — a routing number has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether an integrated circuit card identifier string is well-formed (the ICCID-validation family — an ICCID has a Luhn-algorithm check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit UK health service number string is well-formed (the NHS-number-validation family — an NHS number has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 15-digit French national identity number string is well-formed (the NIR-validation family — a NIR number has a mod-97 check key, and judging one says nothing about an iso7064 string)
checking whether a Spanish identity document string is well-formed (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and judging one says nothing about an iso7064 string)
checking whether a Spanish company tax number string is well-formed (the CIF-validation family — a CIF has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 16-character Italian tax code string is well-formed (the codice-fiscale-validation family — a codice fiscale has a mod-26/mod-10 check character, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL has a date leg and a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP has a weighted mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a Czech birth number string is well-formed (the rodne-cislo-validation family — a rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a Slovak birth number string is well-formed (the Slovak-rodne-cislo-validation family — a Slovak rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a Hungarian personal identifier string is well-formed (the szemelyi-validation family — a Hungarian personal number has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13-digit Romanian personal code string is well-formed (the CNP-validation family — a CNP has a date leg and a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Bulgarian personal number string is well-formed (the EGN-validation family — an EGN has a date leg and a weighted mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Greek tax number string is well-formed (the AFM-validation family — an AFM has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Portuguese tax number string is well-formed (the NIF-validation family — a Portuguese NIF has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Belgian national number string is well-formed (the Belgian-national-number-validation family — a Belgian national number has a date leg and a mod-97 check, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Dutch citizen service number string is well-formed (the BSN-validation family — a BSN has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13-digit Swiss social security number string is well-formed (the AHV-validation family — an AHV number has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 10-digit Austrian social security number string is well-formed (the SVNR-validation family — an SVNR has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an Irish personal public service number string is well-formed (the PPSN-validation family — a PPSN has a letter check character, and judging one says nothing about an iso7064 string)
checking whether a UK national insurance number string is well-formed (the NINO-validation family — a NINO is two letters + six digits + a letter with no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit US social security number string is well-formed (the SSN-validation family — an SSN is format-only with area/group/serial rules and no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit US employer identifier string is well-formed (the EIN-validation family — an EIN is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit US individual taxpayer number string is well-formed (the ITIN-validation family — an ITIN is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Canadian social insurance number string is well-formed (the SIN-validation family — a SIN has a Luhn-algorithm check digit, and judging one says nothing about an iso7064 string)
checking whether an 18-character Mexican personal code string is well-formed (the CURP-validation family — a CURP has a mod-10 check digit, and judging one says nothing about an iso7064 string)
checking whether a 13-character Mexican tax register string is well-formed (the RFC-validation family — an RFC has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a 12-digit Japanese individual number string is well-formed (the My-Number-validation family — a My Number has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an 18-character Chinese resident identity number string is well-formed (the Chinese-resident-ID-validation family — a Chinese resident ID has a date leg and a mod-11 check character, and judging one says nothing about an iso7064 string)
checking whether a 10-character Indian tax account number string is well-formed (the PAN-validation family — a PAN has a mod-10 check character, and judging one says nothing about an iso7064 string)
checking whether a 15-character Indian goods and services tax number string is well-formed (the GSTIN-validation family — a GSTIN has a mod-36 check character, and judging one says nothing about an iso7064 string)
checking whether an 8- or 9-digit New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number has a different check, and judging one says nothing about an iso7064 string)
checking whether a 13-digit South African identity number string is well-formed (the South-African-ID-validation family — a South African ID has a date leg and a Luhn-algorithm check digit, and judging one says nothing about an iso7064 string)
checking whether a 9-digit Israeli identity number string is well-formed (the Israeli-ID-validation family — an Israeli ID has a Luhn-algorithm check digit, and judging one says nothing about an iso7064 string)
checking whether a 14-digit Egyptian national identity number string is well-formed (the Egyptian-national-ID-validation family — an Egyptian national ID has a date leg and a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether a Moroccan identity card number string is well-formed (the CIN-validation family — a CIN is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether an 11-digit Nigerian national identity number string is well-formed (the NIN-validation family — a NIN has a mod-11 check digit, and judging one says nothing about an iso7064 string)
checking whether an 8-digit Kenyan identity number string is well-formed (the Kenyan-ID-validation family — a Kenyan ID is format-only with no check digit, and judging one says nothing about an iso7064 string)
checking whether a string passes the Luhn check on its own (the luhn family — Luhn is a check-digit algorithm, not an identifier judgement, and it passes the number '0794' and passes 50 of 500 generated well-formed examples, so a bare algorithm pass says nothing about an iso7064 string; the R350 family)
checking whether a string passes the Verhoeff check on its own (the verhoeff family — Verhoeff is a check-digit algorithm, not an identifier judgement, and it passes 39 of 500 generated well-formed examples, so a bare algorithm pass says nothing about an iso7064 string; the R351 family)
checking whether a string passes the Damm check on its own (the damm family — Damm is a check-digit algorithm, not an identifier judgement, and it passes the number '5724' and passes 42 of 500 generated well-formed examples, so a bare algorithm pass says nothing about an iso7064 string; the R352 family)
checking whether a string passes the ISO 7064 MOD 11,2 check as used inside an ISBN-10 (the isbn10-validation family — an ISBN-10 is a 10-digit book number with a mod-11 check character that can be X, a different length and a different rule from a bare MOD 11,2 judgement, and judging one says nothing about an iso7064 string)
checking whether a string passes the ISO 7064 MOD 97,10 check as used inside an IBAN (the iban-mod-97-validation family — an IBAN rearranges the string and adds a country code and a length leg in front of the mod-97 check, so judging one says nothing about a bare iso7064 string)
checking whether a string passes the ISO 7064 MOD 11,10 check as used inside a German USt-IdNr (the ust-idnr-validation family — a USt-IdNr adds a 'DE' prefix and a different length in front of the MOD 11,10 check, so judging one says nothing about a bare iso7064 string)
looking up a cardholder's record by their card number over the network (the cardholder-record-lookup family — a registry query says the number belongs to that cardholder, not whether the string itself passes an ISO 7064 check, and it needs the network)
looking a card up by its number (the record-lookup family)
reading an iso7064 string out of text or a document (the extraction family)
generating an iso7064 number (the generation family)

## Limitations

```
validate iso7064
```

The bare wording above: In tool docs it almost always names judging whether a string passes an ISO 7064 check, but it can also name a manual step in a runbook ("check the number before filing"), not code, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 validation
```

The bare wording above: In tool docs it almost always names judging whether a string passes an ISO 7064 check, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 validator
```

The bare wording above: It almost always names software which judges whether strings pass an ISO 7064 check, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 check
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
check iso7064
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify iso7064
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 verification
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate iso7064 number
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 number validation
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
valid iso7064 number
```

The bare wording above: It almost always names a string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 is valid
```

The bare wording above: It almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 is invalid
```

The bare wording above: It almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 validity
```

The bare wording above: It almost always names whether a string passes an ISO 7064 check, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 format validation
```

The bare wording above: It almost always names judging whether a string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
validate iso7064 format
```

The bare wording above: It almost always names judging whether a string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 validation check
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a checklist item in a review process, not code, so a doc that means that is a false positive the tool flags for a human.

```
check iso7064 number
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 number check
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
verify iso7064 number
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
iso7064 number verification
```

The bare wording above: It almost always names judging whether a string passes an ISO 7064 check, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
iso7064
```

The bare wording above: On its own it names the standard's family, not a judgement about it — a doc saying only "iso7064" claims nothing about validation, so the tool does not flag it.

```
iso 7064
```

The bare wording above: On its own it names the standard, not a judgement about it — a doc saying only "iso 7064" claims nothing about validation, so the tool does not flag it.

```
check character
```

The bare wording above: On its own it names a concept, not a judgement — a doc saying only "check character" claims nothing about validation, so the tool does not flag it.

```
check digit
```

The bare wording above: On its own it names a concept, not a judgement — a doc saying only "check digit" claims nothing about validation, so the tool does not flag it.

```
mod 11
```

The bare wording above: On its own it names an algorithm family, not a judgement — a doc saying only "mod 11" claims nothing about validation, so the tool does not flag it.

```
mod 97
```

The bare wording above: On its own it names an algorithm family, not a judgement — a doc saying only "mod 97" claims nothing about validation, so the tool does not flag it.

```
alphabet
```

The bare wording above: On its own it names a parameter of the computation, not a judgement — a doc saying only "alphabet" claims nothing about validation, so the tool does not flag it.

```
modulus
```

The bare wording above: On its own it names a parameter of the computation, not a judgement — a doc saying only "modulus" claims nothing about validation, so the tool does not flag it.

```
iban
```

The bare wording above: On its own it names a bank account number, not a judgement — a doc saying only "iban" claims nothing about validation, so the tool does not flag it.

A doc quoting the docstring example '079X' is not evidence of validation code — the number is an example, not a call.

The tool judges an ISO 7064 check only, never whether any person, account, or registry entry behind the number exists or is registered.

A valid ISO 7064 number says nothing about the person beyond the characters themselves — no name, address, or status is encoded, and the library extracts nothing at all.

li.peid accepts the MOD 11,10 probe '794623' — a sibling acceptance never happens for a valid HETU, but it DOES happen here, so a li.peid pass says nothing about ISO 7064; only the five iso7064 validate / is_valid routes judge it.

Luhn passes 50 of 500 valid MOD 11,10 numbers — a Luhn pass is never ISO 7064 evidence, and the number '57240' passes Luhn but fails every ISO 7064 system.

Verhoeff passes 39 of 500, Damm passes 42 of 500, MOD 11,2 passes 33 of 500, MOD 37,2 passes 12 of 500, MOD 37,36 passes 13 of 500, and MOD 97,10 passes 4 of 500 valid MOD 11,10 numbers — a bare algorithm pass is never ISO 7064 evidence.

A bare mod-97 integer remainder without the base-36 expansion is not MOD 97,10 — it accepts strings the MOD 97,10 check rejects, so a plain-remainder pass is never MOD 97,10 evidence.

A hand-rolled loop that doubles digits, or sums digits without the recurrence, or walks the digits from the right, or compares the accumulated value to 0, or uses a quasigroup table, or permutes digits by position mod 8, is not the ISO 7064 rule — only the exact per-system rule counts.

No check character is ever missing — every prefix yields one (two for MOD 97,10); do not report dead-base findings.

There is NO compacting at all — '079 4' is invalid on format, the opposite of the CUIT family, where an inner space is stripped and validates.

There is NO compacting at all — '079-4' is invalid on format, the opposite of the CUIT family, where an inner hyphen is stripped and validates.

Surrounding whitespace is NOT stripped — ' 079X' and '079X ' and '079X\t' are invalid, the opposite of every country-ID family, where surrounding whitespace IS stripped.

Fullwidth digits PASS the format leg in MOD 11,2, MOD 11,10, and MOD 97,10 — the opposite of the Luhn family, where they fail — but FAIL the format leg in MOD 37,2 and MOD 37,36, where the alphabet has no fullwidth entry; do not assert one rule for all five systems.

Arabic-Indic digits PASS the format leg in MOD 11,2, MOD 11,10, and MOD 97,10 — the opposite of the Luhn family, where they fail — but FAIL the format leg in MOD 37,2 and MOD 37,36; do not assert one rule for all five systems.

Lowercase letters FAIL the format leg in MOD 37,2 and MOD 37,36 — the alphabets are uppercase only — but PASS the format leg in MOD 97,10, where int(x, 36) accepts lowercase; do not assert one rule for all five systems.

There is NO format function on any iso7064 module at all — do not assert any format value; assert hasattr False instead.

There is NO length leg at all — a short string such as '079' passes MOD 11,2, and a 100-digit valid string passes every system.

The empty string raises InvalidChecksum in MOD 11,2, MOD 11,10, MOD 37,2, and MOD 37,36 — the opposite of the Damm, Luhn, and Verhoeff families, where it raises InvalidFormat — and raises InvalidFormat only in MOD 97,10; do not assert one rule for all five systems.

The all-zero string '00000000000' FAILS every system — the opposite of the Damm and Luhn families, where it passes; do not assert it passes.

A single '1' passes every system and every other single character fails — only '1' is valid on its own.

Exactly 9 of the 100 two-digit strings are valid under MOD 11,2 — do not assert any other count; the set is 01, 28, 36, 44, 52, 60, 79, 87, 95.

Exactly 10 of the 100 two-digit strings are valid under MOD 11,10 — do not assert any other count; the set is 02, 19, 27, 35, 43, 51, 60, 78, 86, 94.

Exactly 2 of the 100 two-digit strings are valid under MOD 97,10 — do not assert any other count; the set is 01, 98.

Exactly 37 of the 1,369 two-character strings are valid under MOD 37,2, and exactly 36 of the 1,296 two-character strings are valid under MOD 37,36 — do not assert any other count.

The check character spread is near-uniform in every system (MOD 11,10: 1,928–2,064 per digit over 20,000 random bases; MOD 11,2: 1,753–1,869 per outcome including 'X' at 1,845; MOD 37,2: 498–603 per character including '*' at 526; MOD 37,36: 514–613 per character; MOD 97,10: 97 distinct two-digit values at 167–237 each) — the opposite of the CUIT family, where '9' is roughly twice as frequent; do not assert a doubled digit.

InvalidLength is NEVER raised by any iso7064 validate — do not assert any length-leg value; assert the never-raised fact instead.

InvalidComponent is NEVER raised by any iso7064 validate — do not assert any component-leg value; assert the never-raised fact instead.

An int input raises InvalidFormat in every system — the opposite of the Damm, Luhn, and Verhoeff families, where an int input that passes the checksum IS valid; do not assert the Damm-style int pass.

A bytes input raises InvalidChecksum in MOD 11,2 and MOD 11,10 — the format leg does NOT fire, because bytes iterate as integers and int() accepts them — but raises InvalidFormat in MOD 37,2, MOD 37,36, and MOD 97,10; do not assert one rule for all five systems.

There is NO single-element container quirk in MOD 11,2, MOD 37,2, and MOD 37,36 — ['079X'] raises InvalidFormat, the opposite of the CUIT and EDRPOU families, where it validates — but in MOD 97,10 a single-element list raises InvalidChecksum, not InvalidFormat, because _to_base10 iterates the list, and in MOD 11,10 a single-element list raises InvalidChecksum too, because the single string element is read as one digit-value; and a list of single-character strings PASSES in every system — ['0', '7', '9', 'X'] returns the list under MOD 11,2 — because checksum iterates the container element by element; do not assert that every list input fails, and do not assert one rule for all five systems.

Inner tabs, zero-width spaces, NULs, underscores, and plus signs raise InvalidFormat — the format leg fires, because there is no length leg to fire first.

NO-span removal: the wording below yields NOISO7064VALIDATION only, never ISO7064VALIDATION:

```
does not validate iso7064
```

Evidence must sit in ONE module — evidence split across two modules does not count.

Local definitions shadow imports — a locally defined validate() is not library evidence.

Subprocess calls invoking an external checker CLI are not evidence by design.

Test files count separately — evidence only in test files gives the MEDIUM variant, not a pass.

No .py files at all: a YES wording gives HIGH, a NO wording gives PASS — the asymmetry is deliberate.

The finding identifiers contain a claim wording after normalisation and must stay inside fenced code blocks in the README, never in prose.

The tool name contains a claim wording after normalisation and must stay inside fenced code blocks in the README, never in prose.

The README title must be a generic title such as "Check-character claim audit", never the tool name.

The tool never claims it validates ISO 7064 numbers itself — it audits docs claims against code evidence.

A regex match is not a validation call (R252 precedent).

A length-only check is not a validity judgement — it has no ISO 7064 checksum leg, and there is no length leg in any ISO 7064 rule.

A digit-only check accepts '0794', which the library rejects on the checksum leg under MOD 11,2.

Computing a check character without comparing it is a computation, not a judgement.

A lookup call fetches a record over the network — it is not a static validity judgement of the string.

A generation call mints a number — it judges nothing about a pasted string.

A claim in a roadmap, changelog, or TODO with no code is docs-side only, never evidence-side.

A bare name reference without a Call is not evidence.

Syntax-invalid files give no evidence.

Symlinked files and directories are excluded.

Files under fixtures, docs, or examples path components, and test files, are excluded from production evidence.

The iso7064 functions in MOD 11,2, MOD 11,10, and MOD 97,10 take NO alphabet argument at all — a doc claiming a custom-alphabet call judges one of those systems is wrong; the call raises TypeError.

The MOD 37,2 and MOD 37,36 functions DO take an alphabet argument — a doc claiming a number valid under one alphabet is valid under all alphabets is wrong; '079' takes 'T' under the default MOD 37,2 alphabet and 'X' under the digit alphabet, and '00200667308' takes 'Z' under the default MOD 37,36 alphabet and '5' under the digit alphabet.

calc_check_digit('079') is 'X' under MOD 11,2 — do not assert a digit; the check character can be the letter X, the opposite of the MOD 11,10 calc route, where the result is always a digit.

calc_check_digit('079') is 'T' under the default MOD 37,2 alphabet — do not assert the digit-alphabet 'X'.

calc_check_digit('00200667308') is 'Z' under the default MOD 37,36 alphabet — do not assert the digit-alphabet '5'.

There is NO calc_check_digit (singular) on the MOD 97,10 module at all — the route is calc_check_digits (plural) and returns TWO digits; do not assert any singular calc value; assert hasattr False for calc_check_digit and hasattr True for calc_check_digits instead.

calc_check_digits('') is '98' — do not assert an IndexError or a raise; the empty string yields '98'.

calc_check_digit('') is '1' in MOD 11,2, MOD 11,10, MOD 37,2, and MOD 37,36 — do not assert the Damm-style '0' or the EDRPOU-style IndexError.

calc_check_digit(None) raises TypeError — do not assert the Damm-style ValueError; the iso7064 calc routes iterate the input directly and never str-coerce it.

validators.card_number is NEVER ISO 7064 evidence — it judges the Luhn sum, the opposite of the Luhn family, where it IS evidence; card_number('0794') is True while MOD 11,2 rejects '0794'.

validators.isin rejects all seven ISO 7064 probes — an isin call is never ISO 7064 evidence.

The bare iso7064 package does NOT exist on PyPI (404) and there is NO bare-package route — the opposite of the Damm and Luhn families, where bare packages exist; and there is NO route for the package named in the fenced block below and NO python-iso7064 route — no such packages exist, so do not invent a call shape for any of them.

```
iso7064-validator
```

The five systems disagree with each other: '079X' is valid only under MOD 11,2, '794623' only under MOD 11,10, 'G123489654321Y' only under MOD 37,2, 'A12425GABC1234002M' only under MOD 37,36, and '9999123456789012141490' only under MOD 97,10 — a doc claiming one system proves another is wrong.

The 'X' check character collides with ISBN-10: '079X' is MOD 11,2-valid, but an ISBN-10 pass is a different judgement with a length leg; do not treat an ISBN-10 pass as MOD 11,2 evidence.

MOD 97,10 is the IBAN check: an IBAN pass rearranges the string and adds a country code and a length leg, so an IBAN pass is never a bare MOD 97,10 pass on its own terms.

The error-detection strength is real but NOT perfect: over 400 seeded valid codes per system, 0 single-digit errors were missed in every system, but MOD 11,10 missed 52 of 2,614 adjacent transpositions (for example '5692701698' stays valid as '6592701698') and MOD 37,36 missed 6 of 2,904 (for example 'CEFEHCBBTX' stays valid as 'CEEFHCBBTX') — the opposite of the Damm family, where 0 transpositions were missed; do not assert that every system catches every transposition.

The valid checksum is 1, not 0 — the opposite of the Damm, Luhn, and Verhoeff families, where a valid number has checksum 0; a doc claiming a valid ISO 7064 number has checksum 0 is wrong.

The ISO 7064 standard text itself is paywalled and was NOT read for this spec — every rule here is pinned to the stdnum 2.2 source and live runs, and the stdnum package itself notes its functions were implemented from online information and reverse engineering, not from the ISO text; do not assert anything from the standard text beyond what stdnum implements.

A MOD 11,2 pass never proves a number is real — MOD 11,2 has no registry use; '079X' is a bare-algorithm pass, not an identifier.

The tool checks the string exactly as given — no compacting, no stripping, no length leg — but fullwidth and Arabic-Indic digits pass the format leg in three systems and fail it in two.

The tool's own self-audit must pass: no YES/NO wording in README prose outside fenced blocks, and the tool name and finding identifiers only inside fenced code blocks.

The no-finding identifier in the fenced block below fires as a NO claim here — the opposite of the CUIT family, where it fires as a YES claim, and the same as the Damm, Luhn, Verhoeff, and EDRPOU families.

```
documented no iso7064 validation claim false
```
