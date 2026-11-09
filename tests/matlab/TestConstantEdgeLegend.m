classdef TestConstantEdgeLegend < matlab.unittest.TestCase
methods (Test)
function constantHasTrueValueAndMatchingSwatch(t)
for c=[-realmax -2 0 realmax]
p=struct('NodeCount',2,'EdgeCount',2,'NodeModules',[c;c],'EdgeValues',[c;c],'RoiMeshes',[]);
s=brainnet.core.VisualizationSettings().withPatch(struct('image',struct('show_colorbar',true), ...
'node',struct('color_mode','mapped'),'edge',struct('color_mode','mapped','mapped_value_mode','signed')));
e=brainnet.render.internal.figureAnnotationEntries(p,s);
t.verifyEqual(e(1).limits,[c c]);t.verifyEqual(e(2).limits,[c c]);
t.verifyTrue(contains(e(1).labels,"constant"));
map=brainnet.core.Colormap.sample(s.section('node').colormap,256);
t.verifyEqual(e(1).map,map(1,:));
colors=brainnet.render.internal.mappedEdgeColors([c;c],s.section('edge'));
t.verifyEqual(colors,repmat(e(2).map,2,1));
end
end
function invalidAndEmptyDomains(t)
t.verifyError(@()brainnet.render.internal.mappedDomain([],[2 1]),'BNV:MappedColor:InvalidRange');
t.verifyError(@()brainnet.render.internal.mappedDomain([1 2],[1 1]),'BNV:MappedColor:ConflictingRange');
t.verifyError(@()brainnet.render.internal.mappedDomain(Inf,[]),'BNV:MappedColor:InvalidValues');
t.verifyError(@()brainnet.render.internal.mappedDomain(1i,[]),'BNV:MappedColor:InvalidValues');
[v,~,status]=brainnet.render.internal.mappedDomain([],[]);t.verifyEmpty(v);t.verifyEqual(status,"no_data");
end
function transformedAndExplicitDomains(t)
s=brainnet.core.VisualizationSettings().withPatch(struct('edge',struct('mapped_value_mode','absolute')));
c=brainnet.render.internal.mappedEdgeColors([-2;2],s.section('edge'));
map=brainnet.core.Colormap.sample(s.section('edge').colormap,64);t.verifyEqual(c,repmat(map(end,:),2,1));
[~,limits,status]=brainnet.render.internal.mappedDomain([2 2],[0 4]);t.verifyEqual(limits,[0 4]);t.verifyEqual(status,"continuous");
end
end
end
