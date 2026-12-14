# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCache

CDN caching of the public page and purging your own Cloudflare zone.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cdn** | **bool** | Let CDNs (yours or ours) cache this page when nothing on it varies per visitor. Default false. | [optional] 
**s_max_age** | **int** | Seconds a CDN may serve its copy. Default 300. | [optional] 
**stale_while_revalidate** | **int** | Seconds a CDN may serve a stale copy while it refetches. Default 3600. | [optional] 
**cloudflare_purge** | **bool** | Purge your own Cloudflare zone (Integrations → Cloudflare) when the page changes. Default false. | [optional] 
**cloudflare_purge_mode** | **str** | files: every URL of the page (base, each language, ?lang&#x3D;), any plan. prefixes: also purge by path prefix (Cloudflare Enterprise). Default files. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_cache import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCache

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCache from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_cache_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCache.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCache.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_cache_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_cache_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCache from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_cache_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCache.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_cache_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


