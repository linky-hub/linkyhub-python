# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAutomations

Automatic emails: welcome on subscribe, abandoned-checkout reminder.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**welcome_email** | **bool** | Email new newsletter subscribers once they join. Default false. | [optional] 
**welcome_subject** | **str** | Welcome email subject. {name} &#x3D; your name. Default “Welcome — thanks for subscribing to {name}”. | [optional] 
**welcome_body** | **str** | Welcome email text. {name}, {page} (your page link). Default a short thank-you. | [optional] 
**abandoned_checkout** | **bool** | Email buyers who started a checkout and did not pay. Default false. | [optional] 
**abandoned_delay_minutes** | **int** | How long after the checkout started. Default 60. | [optional] 
**abandoned_subject** | **str** | Reminder subject. {product}, {name}. Default “Still thinking about {product}?”. | [optional] 
**abandoned_body** | **str** | Reminder text. {product}, {name}, {page}. Default a short nudge with the page link. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_automations import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAutomations

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAutomations from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_automations_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAutomations.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAutomations.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_automations_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_automations_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAutomations from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_automations_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAutomations.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_automations_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


