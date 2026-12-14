# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsSeo

Search indexing and share meta. Title and description templates: seoTitle / seoDescription labels.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **bool** | Let search engines list the page. Default true (drafts and locked pages are never indexed). | [optional] 
**follow** | **bool** | Let search engines follow the page’s links. Default true. | [optional] 
**noarchive** | **bool** | Ask search engines not to keep a cached copy. Default false. | [optional] 
**noimageindex** | **bool** | Ask search engines not to index the page’s images. Default false. | [optional] 
**og_type** | **str** | Open Graph type. Default profile. | [optional] 
**twitter_card** | **str** | X/Twitter card size. Default summary_large_image. | [optional] 
**twitter_handle** | **str** | The creator’s X handle (twitter:creator). | [optional] 
**og_image_alt** | **str** | Alt text of the share image. Default the page title. | [optional] 
**site_name** | **str** | og:site_name, {name}/{username} filled in. Default {name}. | [optional] 
**twitter_site** | **str** | twitter:site handle. Default none. | [optional] 
**locked_preview** | **str** | Password-protected pages: full shares name and bio as usual; minimal shares only the name. Default full. | [optional] 
**share_image_host** | **str** | Served through your own site (proxy): site links the share image on your address (needs a proxy snippet copied after this option existed). Default linkyhub. | [optional] 
**schema_type** | **str** | What the page is about. Default Person. | [optional] 
**schema_same_as** | **str** | auto: the social links become sameAs. Default auto. | [optional] 
**schema_blocks** | **bool** | Include the blocks’ nodes (FAQ, products, events, reviews, videos, locations, releases). Default true. | [optional] 
**include_in_sitemap** | **bool** | List the page in sitemaps. Default true (never when not indexed). | [optional] 
**verify_google** | **str** | google-site-verification content. | [optional] 
**verify_bing** | **str** | msvalidate.01 content. | [optional] 
**verify_pinterest** | **str** | p:domain_verify content. | [optional] 
**verify_yandex** | **str** | yandex-verification content. | [optional] 
**verify_facebook** | **str** | facebook-domain-verification content. | [optional] 
**title_suffix** | **str** | Appended to the title, e.g. \&quot; | Shop\&quot;. Default none. | [optional] 
**description_max_length** | **int** | Trim the description at a word boundary to this length. Unset &#x3D; as written. | [optional] 
**og_locale** | **bool** | Emit og:locale and og:locale:alternate from the page’s languages. Default true. | [optional] 
**canonical** | **str** | auto: site URL &gt; custom domain &gt; Linky Hub URL; verified: like auto, but the site URL only once the site check has passed; url: canonicalUrl. Default auto. | [optional] 
**canonical_url** | **str** | The canonical when canonical is url. | [optional] 
**site_recheck_days** | **int** | canonical verified: re-run the site check this often (days); a site that no longer serves the page loses the mark. 0 &#x3D; never. Default 7. | [optional] 
**ai_crawlers** | **str** | On a custom domain, robots.txt allows or blocks AI crawlers (GPTBot, ClaudeBot, PerplexityBot…). Default allow. | [optional] 
**llms_txt** | **bool** | Serve an llms.txt for the page (/{username}/llms.txt, /llms.txt on a custom domain). Default false. | [optional] 
**index_now** | **bool** | Tell IndexNow engines (Bing, Yandex…) when the page changes. Default false. | [optional] 
**rename_redirect_days** | **int** | After a username change, the old /{username} redirects here for this many days. Default 0 (off). | [optional] 
**preload_hero** | **bool** | Load the header avatar first (fetchpriority&#x3D;high) for a faster LCP. Default false. | [optional] 
**list_in_sitemap** | **bool** | List the page in the linkyhub.net sitemap. Default false. | [optional] 
**sitemap_priority** | **float** | Sitemap priority, 0–1. Default 0.5 (not emitted when unset). | [optional] 
**focus_keyword** | **str** | Keyword the SEO checklist looks for in title, description, name and alt text. | [optional] 
**checklist** | **bool** | Show the SEO checklist in the editor. Default true. | [optional] 
**publish_warnings** | **bool** | Show the count of open SEO checklist items on the Publish button. Default true. | [optional] 
**preview_targets** | **str** | Previews in the SEO tab: all (Google, iMessage, X), google, share (iMessage and X) or none. Default all. | [optional] 
**structured_data** | **bool** | One schema.org JSON-LD graph: ProfilePage and its entity, plus FAQ, products, events, reviews, videos, releases and locations from blocks (schemaBlocks; each block can opt out). Default false. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_seo import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsSeo

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsSeo from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_seo_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsSeo.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsSeo.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_seo_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_seo_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsSeo from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_seo_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsSeo.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_seo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


