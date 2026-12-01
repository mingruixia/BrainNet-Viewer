classdef TestNonhumanAtlasSurfaces < matlab.unittest.TestCase
    properties
        AtlasRoot
    end

    methods (TestClassSetup)
        function setUpReader(testCase)
            root = fileparts(fileparts(fileparts(mfilename('fullpath'))));
            testCase.applyFixture(matlab.unittest.fixtures.PathFixture( ...
                fullfile(root, 'src', 'matlab', 'BrainNetViewer')));
            testCase.AtlasRoot = fullfile(root, 'resources', 'atlases', 'nonhuman');
        end
    end

    methods (Test)
        function allenMouse(testCase)
            testCase.checkMesh("Allen-CCFv3/Allen_CCFv3_2017_root997_RASmm.nv", 49324, 98638);
        end

        function waxholmRat(testCase)
            testCase.checkMesh("WHS-SD-Rat/WHS_SD_rat_brainmask_v1.01_RASmm.nv", 80452, 160912);
        end

        function nmtMacaque(testCase)
            testCase.checkMesh("NMT31Sym/NMT31Sym_midthickness.nv", 81924, 163840);
        end

        function nenckiMonashMarmoset(testCase)
            mesh = testCase.checkMesh("Nencki-Monash/midthickness.lh.nv", 39173, 78016);
            ref = brainnet.core.InputReference("surface", "Nencki-Monash/midthickness.lh.surf.gii");
            original = brainnet.io.readInput(ref, testCase.AtlasRoot);
            % The GIFTI point set stores FLOAT32 coordinates as ASCII decimals.
            testCase.verifyEqual(original.DataArrays{1}.DataType, "NIFTI_TYPE_FLOAT32");
            testCase.verifyEqual(single(mesh.Coordinates.'), single(original.Coordinates));
            testCase.verifyEqual(mesh.Faces, original.Faces);
        end

        function marmosetAreaIdsFollowVertexOrder(testCase)
            ref = brainnet.core.InputReference("surface_map", "Nencki-Monash/labels.lh.txt");
            ids = brainnet.io.readInput(ref, testCase.AtlasRoot);
            testCase.verifySize(ids, [39173, 1]);
            % Fingerprint of the original labels.lh.label.gii array in vertex order.
            testCase.verifyEqual(brainnet.io.internal.numericSha256(ids), ...
                "da7590a0c901e3b926f11b36cd1ec6ae7d1c05cd66debd6798cdcc21cf38ac0b");
        end
    end

    methods (Access = private)
        function mesh = checkMesh(testCase, path, vertices, triangles)
            mesh = brainnet.io.readInput(brainnet.core.InputReference("surface", path), testCase.AtlasRoot);
            testCase.verifySize(mesh.Coordinates, [3, vertices]);
            testCase.verifyTrue(all(isfinite(mesh.Coordinates), 'all'));
            testCase.verifySize(mesh.Faces, [triangles, 3]);
            faces = mesh.Faces;
            testCase.verifyTrue(all(faces >= 1 & faces <= vertices & faces == fix(faces), 'all'));
        end
    end
end
