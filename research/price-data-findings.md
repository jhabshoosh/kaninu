# Israeli Supermarket Price Data: Research Findings

## 1. The Regulation

### Background

Following widespread social protests in Israel in 2011 over the high cost of living, the Israeli Knesset passed the **"Law for Enhancement of Competition in the Food Sector"** (חוק לקידום התחרות בענף המזון), commonly known as the **Food Act** (חוק המזון), on **March 27, 2014**.

An important component of this law was a **price transparency clause** (שקיפות מחירים) requiring large supermarket chains to publish the prices of every product sold in every store online and to update them continuously.

### Key Dates

| Date | Event |
|------|-------|
| 2011 | Social protests over cost of living |
| March 2014 | Food Act passed by the Knesset |
| January 2015 | Most provisions of the Food Act enter into force |
| May/June 2015 | Price transparency requirement becomes effective |

### Requirements

- **Who must comply**: Large supermarket chains. Small grocery stores ("mom-and-pop" shops) and drugstores are exempt.
- **What must be published**: The price of every product sold in every physical store, published as a daily online file, separately for each store/branch.
- **Update frequency**: A full daily file must be published. When a price changes, an updated file must be published within one hour.
- **Where**: Data is published on each chain's designated website, with links aggregated on the Consumer Protection and Fair Trade Authority (CPFTA) website at [gov.il](https://www.gov.il/he/pages/cpfta_prices_regulations).

### Impact

Research by Ater and Rigbi documented significant positive effects:
- A 4-5% drop in prices after the regulation took effect
- Sharp decline in price dispersion across stores
- Israeli consumers saved approximately $27/month on average
- Independent price comparison websites emerged soon after May 2015

### Enforcement

Violations of price marking obligations can result in fines of up to ILS 25,000 per violation, and may also lead to private lawsuits or class actions.

---

## 2. Data Access: How Each Chain Publishes Prices

There are three main data hosting providers used by the chains:

### Provider 1: Shufersal Direct (prices.shufersal.co.il)

- **URL**: `http://prices.shufersal.co.il/`
- **Chains**: Shufersal only (all sub-chains: Sheli, Yesh, Deal, Express, BE, etc.)
- **Access**: Direct download, no authentication required
- **Structure**: Web page listing gz files organized by store/branch, with pagination (86+ pages, ~854 branches)
- **File naming**: `Price[barcode]-[store-number]-[timestamp].gz`
- **Categories available**: Prices (PriceFull), Promotions (PromoFull), Store info (Stores)

### Provider 2: Cerberus / publishedprices.co.il (NCR)

- **URL**: `https://url.retail.publishedprices.co.il/`
- **Chains using Cerberus**:
  - Rami Levy (רמי לוי)
  - Tiv Taam (טיב טעם)
  - Victory (ויקטורי)
  - Dor Alon
  - Osher Ad
  - Hazi Hinam
  - Keshet Taamim
  - Yohananof
  - Machsanei HaShuk
  - Machsanei Lahav
  - Fresh Market / Super Dosh
  - And others
- **Access**: Cerberus Web Client (FTP-like interface by NCR L.T.D.). Requires a login, but credentials are chain-specific and publicly known (used in open-source scrapers).
- **Note**: Some chain endpoints may be **blocked from outside Israel**.

### Provider 3: Chain-Specific Direct Sites

| Chain | URL | Notes |
|-------|-----|-------|
| Mega | `http://publishprice.mega.co.il/` + date | Direct download |
| Yeinot Bitan | `http://www.ybitan.co.il/pirce_update` | Direct |
| Eden Teva Market | `http://operations.edenteva.co.il/Prices/index` | Direct |
| Co-Op | `coopisrael.coop/home/prices`, `/promos`, `/branches` | Direct, separate endpoints |

### Coverage for Kaninu's Target Chains

| Chain | Data Provider | Access URL | Status |
|-------|--------------|------------|--------|
| **Shufersal** | Direct | `http://prices.shufersal.co.il/` | Available, no auth required |
| **Rami Levy** | Cerberus | `https://url.retail.publishedprices.co.il/` | Available, login required |
| **Tiv Taam** | Cerberus | `https://url.retail.publishedprices.co.il/` | Available (historically broken at times) |
| **Victory** | Cerberus | `https://url.retail.publishedprices.co.il/` | Available, login required |

All four of Kaninu's target chains publish data under this regulation.

---

## 3. Data Format

### File Types

The regulation requires chains to publish three types of files:

| File Type | Content | Naming Convention |
|-----------|---------|-------------------|
| **PriceFull** | Complete price list for a specific store/branch, published daily | `PriceFull[ChainId]-[StoreId]-[Timestamp].gz` |
| **Prices** | Hourly delta/update file (only changed prices) | `Price[ChainId]-[StoreId]-[Timestamp].gz` |
| **PromoFull** | Complete list of active promotions for a store | `PromoFull[ChainId]-[StoreId]-[Timestamp].gz` |
| **Promos** | Hourly delta for promotions | `Promo[ChainId]-[StoreId]-[Timestamp].gz` |
| **Stores** | List of all stores/branches for a chain | `Stores[ChainId]-[Timestamp].gz` |

### Compression

All files are **gzip-compressed XML** (`.gz` files containing XML).

### Encoding

Files use various encodings: **UTF-8**, **UTF-16**, and **Windows-1255** (Hebrew). This inconsistency across chains is a known challenge.

### XML Wrapper Format

Some chains (especially Shufersal) wrap their XML in an SAP ABAP namespace:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<asx:abap xmlns:asx="http://www.sap.com/abapxml" version="1.0">
  <asx:values>
    <!-- Content here -->
  </asx:values>
</asx:abap>
```

Other chains use simpler XML structures. The schemas are **not uniform across chains**.

### Stores File Structure

```xml
<CHAINID>7290027600007</CHAINID>
<STORES>
  <STORE>
    <SUBCHAINID>1</SUBCHAINID>
    <STOREID>001</STOREID>
    <BIKORETNO>...</BIKORETNO>
    <STORETYPE>1</STORETYPE>          <!-- 1=physical, 2=online, 3=both -->
    <CHAINNAME>שופרסל</CHAINNAME>
    <SUBCHAINNAME>שופרסל שלי</SUBCHAINNAME>
    <STORENAME>...</STORENAME>
    <ADDRESS>...</ADDRESS>
    <CITY>תל אביב</CITY>
    <ZIPCODE>...</ZIPCODE>
  </STORE>
</STORES>
```

### Price File Structure (PriceFull)

Based on the standardized schema used by the database projects, the price XML files contain these fields per item:

| Field | Description | Example |
|-------|-------------|---------|
| `ItemCode` | Barcode (EAN-13) or internal code | `7290000000123` |
| `ItemType` | 0 = internal code, 1 = barcode | `1` |
| `ItemName` | Product name (Hebrew) | `חלב תנובה 3% 1 ליטר` |
| `ManufacturerName` | Manufacturer name | `תנובה` |
| `ManufacturerItemDescription` | Manufacturer's product description | `חלב מפוסטר 3% שומן` |
| `ManufactureCountry` | Country of manufacture | `ישראל` |
| `UnitQty` | Unit quantity | `1` |
| `Quantity` | How many grams/liters/units | `1000` |
| `UnitOfMeasure` | Unit type (gram, liter, etc.) | `מ"ל` |
| `bIsWeighted` | 1 if sold by weight (bulk), 0 if fixed | `0` |
| `QtyInPackage` | Number of units in a package | `1` |
| `ItemPrice` | Price in NIS | `6.90` |
| `UnitOfMeasurePrice` | Price per standard unit (per 100g/ml) | `0.69` |
| `AllowDiscount` | Whether item is eligible for promotions | `1` |
| `ItemStatus` | Product status code | `0` |

Each file also contains header fields:
- `ChainId` / `CHAINID` — GS1 chain identifier
- `SubChainId` / `SUBCHAINID` — Sub-chain number
- `StoreId` / `STOREID` — Store/branch number
- `BikoretNo` / `BIKORETNO` — Verification/audit number

### Promotions File Structure (PromoFull)

| Field | Description |
|-------|-------------|
| `PromotionId` | Chain-issued promotion ID |
| `PromotionDescription` | Description of the promotion |
| `PromotionStartDate` | Start date |
| `PromotionStartHour` | Start hour |
| `PromotionEndDate` | End date |
| `PromotionEndHour` | End hour |
| `RewardType` | Type of reward |
| `AllowMultipleDiscounts` | Whether "kefel mivtzaim" (stacking) is allowed |
| `MinQty` | Minimum quantity to trigger promotion |
| `MaxQty` | Maximum quantity |
| `DiscountRate` | Discount percentage or amount |
| `DiscountType` | 0 = relative (%), 1 = absolute (NIS) |
| `MinPurchaseAmnt` | Minimum purchase amount |
| `DiscountedPrice` | Final discounted price |
| `DiscountedPricePerMida` | Discounted price per unit |
| `AdditionalIsCoupon` | 1 if requires coupon, 0 if not |
| `Remarks` | Additional notes |

Each promotion also references the items and stores it applies to.

---

## 4. Product Identification

### Israeli Barcodes

- Israeli products use **EAN-13** barcodes (international standard)
- The GS1 prefix **729** indicates the barcode was allocated in Israel (not necessarily manufactured there)
- Most products in the data start with **7290** (the full prefix for Israeli-registered products)
- The `ItemCode` field contains the EAN-13 barcode for branded products

### Internal Codes vs. Barcodes

- `ItemType = 1`: The `ItemCode` is an EAN-13 barcode, **usable for cross-chain matching**
- `ItemType = 0`: The `ItemCode` is an **internal chain-specific code** (e.g., for deli items, produce sold by weight, bakery items). These **cannot be used to match across chains**.

### Cross-Chain Matching Strategy

For products with `ItemType = 1` (barcodes), matching across chains is straightforward -- the same barcode appears in multiple chains' data. For `ItemType = 0` products (weighted/internal), matching requires fuzzy text matching on `ItemName` and `ManufacturerItemDescription`, which is error-prone.

---

## 5. Chain Identification (GS1 Codes)

| GS1 Chain ID | Chain Name (English) | Chain Name (Hebrew) |
|-------------|---------------------|---------------------|
| `7290027600007` | Shufersal | שופרסל |
| `7290058140886` | Rami Levy | רמי לוי שיווק השקמה |
| `7290873255550` | Tiv Taam | טיב טעם |
| `7290696200003` | Victory | ויקטורי |
| `7290700100008` | ColBo Hazi Hinam | כל-בו חצי חינם |
| `7290633800006` | Coop | קואופ |
| `7290492000005` | Dor Alon | דור אלון |
| `7290055755557` | Eden Teva Market | עדן טבע מרקט |
| `7290876100000` | Fresh Market | פרש מרקט |
| `7290785400000` | Keshet Taamim | קשת טעמים |
| `7290661400001` | Machsanei HaShuk | מחסני השוק |
| `7290058179503` | Machsanei Lahav | מחסני להב |
| `7290055700007` | Mega | מגה |
| `7290103152017` | Osher Ad | אושר עד |
| `7290873900009` | Super Dosh | סופר דוש |
| `7290803800003` | Yohananof | יוחננוף |
| `7290725900003` | Yeinot Bitan | יינות ביתן |

---

## 6. Open-Source Projects and Tools

### Primary: OpenIsraeliSupermarkets (Recommended)

The most mature and actively maintained ecosystem for working with Israeli supermarket data.

**Scraper: `il-supermarket-scraper`**
- **GitHub**: https://github.com/OpenIsraeliSupermarkets/israeli-supermarket-scarpers
- **PyPI**: `pip install il-supermarket-scraper`
- **Supports**: 36+ chains (all chains listed on gov.il)
- **Latest version**: 0.6.7 (Feb 2026)
- **Features**: Handles authentication for Cerberus chains, daily test suite to detect chain interface changes, Docker support
- **Caveats**: Some scrapers are flaky (Bareket, Quik noted); some sites blocked outside Israel

```python
from il_supermarket_scarper import ScarpingTask

scraper = ScarpingTask(
    enabled_scrapers=["SHUFERSAL", "RAMI_LEVY", "TIV_TAAM", "VICTORY"],
    enabled_file_types=["PRICE_FILE", "STORE_FILE"],
    storage_path="./data"
)
scraper.start()
```

**Parser: `il-supermarket-parser`**
- **GitHub**: https://github.com/OpenIsraeliSupermarkets/israeli-supermarket-parsers
- **PyPI**: `pip install il-supermarket-parser`
- **Purpose**: Converts downloaded XML files into standardized format

```python
from il_supermarket_parsers import ConvertingTask

converter = ConvertingTask(data_folder="./data")
converter.run()
```

### Alternative: fluhus/prices (Go)

- **GitHub**: https://github.com/fluhus/prices
- **Language**: Go
- **Features**: Complete database schema (SQLite/PostgreSQL), well-documented field definitions
- **Best for**: Understanding the data schema; has the most detailed documentation of fields and their meanings
- **Query interface**: http://data.obudget.org/queries/1271/source
- **XML specifications reference**: [Google Drive document](https://drive.google.com/file/d/0Bw2XXw9aHzlCT0xRMV9WSnZIS0E/view) (may be outdated)
- **Known issues doc**: [Google Doc](https://docs.google.com/document/d/168h95u3p-Xx7hSAHj_qKhM2aIo2G3vkmI3qDB1z-bNI/) listing data quality problems

### Alternative: AKorets/israeli-supermarket-data (Python/Jupyter)

- **GitHub**: https://github.com/AKorets/israeli-supermarket-data
- **Purpose**: Converts messy XML into pandas DataFrames / CSV
- **Best for**: Data analysis and exploration

### Alternative: MagenL/SuperCheap (Android)

- **GitHub**: https://github.com/MagenL/SuperCheap
- **Purpose**: Android app for price comparison
- **Data source**: Uses API from Consumer Protection and Fair Trade Authority
- **Chains**: Shufersal, Machsanei HaShuk, Super Bareket, Victory

### Alternative: yonicd/supermarketprices (R)

- **GitHub**: https://github.com/yonicd/supermarketprices
- **Purpose**: R-based data reading and analysis
- **Features**: Documents 16 of 18 chains, includes store XML examples
- **Best for**: Reference for chain URLs and data provider mapping

---

## 7. Update Frequency and Data Freshness

| File Type | Update Schedule |
|-----------|----------------|
| **PriceFull** | Published once daily (typically around 2:00 AM) |
| **Prices** (delta) | Published within 1 hour of any price change |
| **PromoFull** | Published daily |
| **Promos** (delta) | Published within 1 hour of promotion changes |
| **Stores** | Updated as needed (branch openings/closings) |

For Kaninu's PoC, daily ingestion of PriceFull files should be sufficient. Hourly delta files would only be needed for production-level real-time accuracy.

---

## 8. Known Challenges and Limitations

### Data Quality Issues

1. **Non-uniform schemas**: Each chain uses slightly different XML element names, nesting, and encodings. There is no single standard schema enforced across all chains.

2. **Multiple encodings**: Files may be UTF-8, UTF-16, or Windows-1255. Some files have incorrect encoding declarations.

3. **Garbage data**: As noted in the fluhus/prices project: *"Vendors report garbage. Any piece of information presented in this database is brought 'as is' and should be treated as unreliable."*

4. **Inconsistent field values**: The same product may have different descriptions, manufacturer names, or unit measurements across chains.

5. **Weighted items (bIsWeighted=1)**: Products sold by weight (produce, deli, etc.) use internal codes (`ItemType=0`) that are chain-specific and cannot be matched across chains by barcode alone.

6. **Missing data**: Some fields are frequently empty or contain placeholder values.

### Technical Challenges

7. **Geo-blocking**: Some chain data endpoints (especially Cerberus-hosted ones) are **blocked from outside Israel**. This affects development and CI/CD if not running from Israeli infrastructure.

8. **Flaky endpoints**: Some chains' data publishing is unreliable -- sites go down, return errors, or change their interface without notice.

9. **Large data volume**: PriceFull files for a chain like Shufersal with 854+ branches, each containing thousands of products, result in very large datasets.

10. **SAP ABAP XML wrapping**: Shufersal uses a non-standard XML namespace (`asx:abap`) that requires special handling during parsing.

### Price Comparison Challenges

11. **Quantity normalization**: The same product may be listed with different quantities or units across chains (e.g., 1L milk vs. 1000ml milk). Accurate comparison requires normalizing to equivalent quantities.

12. **Promotion complexity**: Promotions have complex conditions (minimum quantities, coupon requirements, stacking rules, time windows) that make "true price" calculation non-trivial.

13. **Store-specific pricing**: Prices can vary between branches of the same chain. For Tel Aviv comparisons, we need to identify the correct branch for each chain.

14. **Product matching for internal codes**: ~15-20% of products (estimated) use internal codes rather than barcodes, making cross-chain matching require fuzzy matching on Hebrew text.

---

## 9. Recommended Approach for Kaninu

### Phase 1: Data Ingestion (PoC)

1. **Use `il-supermarket-scraper`** to download PriceFull and Stores files for our 4 target chains (Shufersal, Rami Levy, Tiv Taam, Victory).

2. **Parse with `il-supermarket-parser`** or build a custom lightweight parser since we only need 4 chains.

3. **Filter to Tel Aviv branches** using the Stores file data (match on `CITY` = `תל אביב` or related).

4. **Store in PostgreSQL** using a schema inspired by fluhus/prices but simplified for our needs.

5. **Run daily** via a cron job or Cloud Scheduler to keep data fresh.

### Phase 2: Product Matching

1. **Barcode-based matching** (ItemType=1): Direct match across chains using `ItemCode`.

2. **For the LLM free-text parsing**: Use GPT-4o to parse user's grocery list into product queries, then search our database by product name and/or barcode.

3. **Defer weighted items** initially: For the PoC, focus on barcode-matched products. Weighted items (produce, deli) can be added later with fuzzy matching.

### Phase 3: Price Comparison

1. **Identify one representative Tel Aviv branch per chain** for the PoC.
2. **Always normalize quantities** when comparing (use `UnitOfMeasurePrice` for per-unit comparison).
3. **Include active promotions** in the comparison when possible.
4. **Calculate total basket cost** per chain, including delivery fees (see `research/delivery-fees.md`).

### Infrastructure Consideration

Since some data endpoints are geo-blocked outside Israel, our data ingestion pipeline should run from **GCP's `me-west1` (Tel Aviv) region** to avoid access issues.

---

## 10. References and Links

### Government

- [CPFTA Price Transparency Page (gov.il)](https://www.gov.il/he/pages/cpfta_prices_regulations)
- [Consumer Protection and Fair Trade Authority](https://www.gov.il/en/departments/consumer_protection_and_fair_trade_authority/govil-landing-page)
- [Price-Controlled Products Search](https://www.gov.il/en/departments/dynamiccollectors/food-price-control-search)

### Data Sources

- [Shufersal Price Transparency Portal](http://prices.shufersal.co.il/)
- [Cerberus/PublishedPrices (Rami Levy, Tiv Taam, Victory, etc.)](https://url.retail.publishedprices.co.il/login)

### Open Source Projects

- [OpenIsraeliSupermarkets - Scraper](https://github.com/OpenIsraeliSupermarkets/israeli-supermarket-scarpers)
- [OpenIsraeliSupermarkets - Parser](https://github.com/OpenIsraeliSupermarkets/israeli-supermarket-parsers)
- [fluhus/prices (Go, best schema docs)](https://github.com/fluhus/prices)
- [AKorets/israeli-supermarket-data (Python/Pandas)](https://github.com/AKorets/israeli-supermarket-data)
- [yonicd/supermarketprices (R, chain URL reference)](https://github.com/yonicd/supermarketprices)
- [MagenL/SuperCheap (Android app)](https://github.com/MagenL/SuperCheap)
- [ganoti/prices (aggregator, chain URL table)](https://github.com/ganoti/prices)

### PyPI Packages

- [`il-supermarket-scraper`](https://pypi.org/project/il-supermarket-scraper/) - v0.6.7 (Feb 2026)
- [`il-supermarket-parser`](https://pypi.org/project/il-supermarket-parser/)

### Academic Research

- [Ater & Rigbi - "The Effects of Mandatory Disclosure of Supermarket Prices" (CEPR)](https://cepr.org/voxeu/columns/effects-mandatory-disclosure-supermarket-prices)
- [Ater & Rigbi - SSRN Paper](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3046703)
- [Ater & Rigbi - "Price Transparency, Media, and Informative Advertising"](https://falk.huji.ac.il/sites/default/files/falkheb/files/ater_rigbi.pdf)

### Data Documentation

- [XML Specifications (Google Drive)](https://drive.google.com/file/d/0Bw2XXw9aHzlCT0xRMV9WSnZIS0E/view) - Official field definitions (may be outdated)
- [Known Data Issues (Google Doc)](https://docs.google.com/document/d/168h95u3p-Xx7hSAHj_qKhM2aIo2G3vkmI3qDB1z-bNI/) - Community-documented problems
