# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsUnpublished

What a not-yet-published page shows.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mode** | **str** | What an unpublished page shows: the notice, a coming-soon page, or a redirect. Default notice. | [optional] 
**launch_at** | **datetime** | Coming soon: launch time (ISO 8601) for a countdown. | [optional] 
**redirect_url** | **str** | Redirect: where visitors go instead. | [optional] 
**collect_emails** | **bool** | Coming soon: a waitlist form that adds visitors to the creator’s audience. Default false. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_unpublished import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsUnpublished

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsUnpublished from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_unpublished_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsUnpublished.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsUnpublished.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_unpublished_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_unpublished_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsUnpublished from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_unpublished_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsUnpublished.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_unpublished_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


