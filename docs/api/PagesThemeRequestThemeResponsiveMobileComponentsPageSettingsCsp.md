# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCsp

Content-Security-Policy of the public page.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**nonce** | **bool** | Give the page&#39;s scripts a per-request nonce in its (report-only) Content-Security-Policy, so browsers ignore &#39;unsafe-inline&#39; for scripts. Makes every view render fresh, so CDN caching is skipped. Default false. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_csp import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCsp

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCsp from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_csp_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCsp.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCsp.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_csp_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_csp_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCsp from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_csp_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsCsp.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_csp_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


