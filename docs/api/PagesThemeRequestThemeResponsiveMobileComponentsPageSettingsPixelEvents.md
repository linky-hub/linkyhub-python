# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPixelEvents

Which events the tracking pixels send.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page_view** | **bool** | Send the page-view event. Default true. | [optional] 
**link_click** | **bool** | Send a conversion event when a visitor opens a link. Default false. | [optional] 
**link_click_event** | **str** | Which standard event a link click sends (mapped to each provider’s name). Default ViewContent. | [optional] 
**email_signup** | **bool** | Send a Lead event when a visitor signs up to the newsletter. Default false. | [optional] 
**checkout** | **bool** | Send an InitiateCheckout event when a visitor starts a checkout. Default false. | [optional] 
**purchase** | **bool** | Send a Purchase event (value and currency) from the order page once a payment completes. Default false. | [optional] 
**server_side** | **bool** | Also send Lead and Purchase from the server (Meta CAPI, TikTok Events API, GA4 Measurement Protocol, Pinterest, Snap, Reddit) for pixels with a server token, only with marketing consent; deduplicated by event id. Default false. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_pixel_events import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPixelEvents

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPixelEvents from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_pixel_events_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPixelEvents.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPixelEvents.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_pixel_events_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_pixel_events_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPixelEvents from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_pixel_events_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPixelEvents.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_pixel_events_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


