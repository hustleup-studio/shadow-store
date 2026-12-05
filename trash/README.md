# Trash - archived Shadow Store items (nothing here is deleted for good)

Archived on 2026-12-06 at Omar's request: the five Store 1 clothing products
were meant to be hidden, but their category cards were still live on
/hoodies/ and /pants/ and their product pages were still published.

Everything below can be restored by moving it back. Git history has it too.

## What is here

`products/` - the five Store 1 clothing product pages, moved whole from
`product/<slug>/`:

| slug | product | last price |
| --- | --- | --- |
| `oversized-hoodie` | هودي أوفرسايز / Oversized Hoodie | 542 EGP |
| `boxy-fit-hoodie` | هودي بوكسي فيت / Boxy Fit Hoodie | 493 EGP |
| `boxy-fit-crewneck` | سويت شيرت كرو نك بوكسي فيت / Boxy Fit Crewneck | 466 EGP |
| `oversized-crewneck` | سويت شيرت كرو نك أوفرسايز / Oversized Crewneck | 475 EGP |
| `sweatpants` | سويت بانتس / Sweatpants | 494 EGP |

`category-pages/` - copies of `hoodies/index.html` and `pants/index.html` as
they were before the five products were taken off them. The live pages were
kept (they still list the Store 2 knit pullovers, t-shirts and pyjama
pieces), only the five Store 1 cards and their structured-data entries were
removed.

## What was changed on the live site

- `hoodies/index.html`: removed the 4 Store 1 cards and their JSON-LD
  ItemList entries; title and description now name knit pullovers and the
  women's sweatshirt.
- `pants/index.html`: removed the sweatpants card and its ItemList entry;
  title and description now name pyjama pants and sets.
- Related-product lists on six Store 2 product pages no longer link to the
  five archived products.
- `sitemap.xml`: the five product URLs are gone.
- Homepage title, meta description and JSON-LD description no longer say
  "هوديز وملابس وكوتشيات" / "hoodies, sweatshirts, sweatpants".

## Images

The five products' photos are still in `assets/` on purpose: the store's
admin database (`store` row, `data.items`) still holds those five items, and
it points at the same image files. Nothing on the site displays them.
If the database rows are cleared later, the photos can move here too.

## Still live but hidden

The five items remain in the admin database, hidden from customers by
`STHIDE` in `index.html` (`hideS1()`). Their prices in `START` are kept in
step so the hidden cards never show stale numbers. To bring a product back:
move its folder out of `trash/products/`, add its card back to the category
page (or restore `trash/category-pages/<page>`), restore its sitemap entry,
and take its id out of `STHIDE`.
