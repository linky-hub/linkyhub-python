# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRevisions

Version history.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**retention_count** | **int** | Keep this many history entries; older ones are deleted. 0 &#x3D; keep all. Default 0. | [optional] 
**auto_snapshot_on_publish** | **bool** | Add a history entry every time the page is published. Default true. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_revisions import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRevisions

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRevisions from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_revisions_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRevisions.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRevisions.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_revisions_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_revisions_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRevisions from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_revisions_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRevisions.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_revisions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


