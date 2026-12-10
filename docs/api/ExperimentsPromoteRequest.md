# ExperimentsPromoteRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**variant_id** | **str** | The variant id. | 

## Example

```python
from linkyhub_api.models.experiments_promote_request import ExperimentsPromoteRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ExperimentsPromoteRequest from a JSON string
experiments_promote_request_instance = ExperimentsPromoteRequest.from_json(json)
# print the JSON string representation of the object
print(ExperimentsPromoteRequest.to_json())

# convert the object into a dict
experiments_promote_request_dict = experiments_promote_request_instance.to_dict()
# create an instance of ExperimentsPromoteRequest from a dict
experiments_promote_request_from_dict = ExperimentsPromoteRequest.from_dict(experiments_promote_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


