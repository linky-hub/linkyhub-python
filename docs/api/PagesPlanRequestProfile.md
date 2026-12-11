# PagesPlanRequestProfile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**display_name** | **str** |  | [optional] 
**bio** | **str** |  | [optional] 
**avatar** | **str** |  | [optional] 
**socials** | **Dict[str, str]** | Platform → URL, in display order. Replaces the whole set. | [optional] 

## Example

```python
from linkyhub_api.models.pages_plan_request_profile import PagesPlanRequestProfile

# TODO update the JSON string below
json = "{}"
# create an instance of PagesPlanRequestProfile from a JSON string
pages_plan_request_profile_instance = PagesPlanRequestProfile.from_json(json)
# print the JSON string representation of the object
print(PagesPlanRequestProfile.to_json())

# convert the object into a dict
pages_plan_request_profile_dict = pages_plan_request_profile_instance.to_dict()
# create an instance of PagesPlanRequestProfile from a dict
pages_plan_request_profile_from_dict = PagesPlanRequestProfile.from_dict(pages_plan_request_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


